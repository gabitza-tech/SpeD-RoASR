import os
import sys
import subprocess

manifests = ["train_dir/manifests/sped_manifests/longer20s_dev_set-clean.json"] #spontaneous_dev.json","train_dir/manifests/SSC-eval2_manifest.json","train_dir/manifests/CDEP_manifest_eval.json","train_dir/manifests/RSC_eval.json", "train_dir/manifests/SSC-eval1_manifest.json"]

out_dir = sys.argv[1] # results dir

model_path = 'train_dir/models/sped_tdt_best10_epoch30-averaged.nemo' 
decoding_strategy = "beam"
decoder = 'ctc'
beam_alpha = [0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.2]
beam_beta = [3,2.5,2,1.5,1,0.5]
ngram_lm = ['train_dir/models/news+bas_6gram_tokens-prune0135.bin']
beam_size = [32,64]

batch_size = 4
cuda = 1

if not os.path.exists(out_dir):
    os.mkdir(out_dir)

for bs in beam_size:
    for ba in beam_alpha:
        for bb in beam_beta:
            for lm in ngram_lm:
            
                model_name = os.path.splitext(os.path.basename(model_path))[0]
                lm_name = os.path.splitext(os.path.basename(lm))[0]

                for (i,manifest_filepath) in enumerate(manifests):
                    results_per_manifest = os.path.join(out_dir,os.path.basename(manifest_filepath).split(".")[0]+".txt")

                    try:
                        os.system(f"python3 speech_to_text_eval.py model_path={model_path} dataset_manifest={manifest_filepath} batch_size={batch_size} decoder_type={decoder} {decoder}_decoding.strategy={decoding_strategy} cuda={cuda} {decoder}_decoding.beam.beam_alpha={ba} {decoder}_decoding.beam.beam_beta={bb} {decoder}_decoding.beam.kenlm_path={lm} {decoder}_decoding.beam.beam_size={bs}")

                        with open("temp.txt","r") as f:
                            result = f.read().strip()

                        with open(results_per_manifest, "a") as f:
                            f.write(result + " " + lm + " " + str(ba) + " " + str(bb) + " " + str(bs) + "\n")

                    except Exception as e:
                        print(e)

os.remove("temp.txt")
