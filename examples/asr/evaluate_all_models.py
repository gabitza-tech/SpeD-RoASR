import os
import sys
import subprocess

manifests = ["train_dir/manifests/sped_manifests/longer20s_dev_set-clean.json"]#["train_dir/manifests/SSC-eval1_manifest.json","train_dir/manifests/SSC-eval2_manifest.json","train_dir/manifests/CDEP_manifest_eval.json","train_dir/manifests/RSC_eval.json", "train_dir/manifests/sped_manifests/spontaneous_dev.json", "train_dir/manifests/sped_manifests/all_dev_data_clean.json"]

models_dir = sys.argv[1] # models directory
out_dir = sys.argv[2] # results dir

decoding_strategy = "greedy_batch"
decoder = 'ctc'

cuda = 1

if not os.path.exists(out_dir):
    os.mkdir(out_dir)

for model in sorted(os.listdir(models_dir)):
    epoch = model.split(".")[0].split("_")[-1]
    print(model)
    print(epoch)

    model_path = os.path.join(models_dir,model)
    model_name = os.path.splitext(model)[0]

    for (i,manifest_filepath) in enumerate(manifests):
        outfile_epoch = os.path.join(out_dir,os.path.basename(manifest_filepath).split(".")[0] + "_e" + epoch +".json")
        results_per_manifest = os.path.join(out_dir,os.path.basename(manifest_filepath).split(".")[0]+".txt")

        batch_size=1#32

        try:
            os.system(f"python3 speech_to_text_eval.py model_path={model_path} output_filename={outfile_epoch} dataset_manifest={manifest_filepath} batch_size={batch_size} decoder_type={decoder} {decoder}_decoding.strategy={decoding_strategy} cuda={cuda}")

            with open("temp.txt","r") as f:
                result = f.read().strip()#.split()[0]

            with open(results_per_manifest, "a") as f:
                f.write(result + " " + model_name + " " + epoch + " \n")

        except Exception as e:
            print(e)

os.remove("temp.txt")
