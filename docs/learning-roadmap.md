# Learning Roadmap (Week 1)

Everyone covers the **Core** section. Each member then goes deeper into their own task area.
Tick items off as you go. The test of understanding: *can you explain it to a teammate without notes?*

## Core (everyone)
- [ ] How a neural network learns: forward pass, loss, backpropagation, gradient descent
- [ ] Convolution, pooling, stride, padding, feature maps, receptive field
- [ ] Classic CNNs: VGG → ResNet (why skip connections matter)
- [ ] Transfer learning: ImageNet-pretrained backbones, freezing vs. fine-tuning
- [ ] Overfitting & regularization: augmentation, dropout, weight decay, early stopping
- [ ] Train / validation / test splits; why the test set must never be touched during training
- [ ] Attention & the Transformer (self-attention, Q/K/V, multi-head attention)
- [ ] Vision Transformer (ViT): patch embeddings, position embeddings, CLS token
- [ ] Grad-CAM: how it produces a heatmap from a CNN
- [ ] PyTorch basics: `Dataset`, `DataLoader`, `nn.Module`, training loop

## Classification track
- [ ] Softmax, cross-entropy, class imbalance (weighted loss, focal loss)
- [ ] Metrics: accuracy, precision, recall, F1, ROC-AUC, confusion matrix
- [ ] Attention modules in CNNs (SE, CBAM), which helps with MWA-Net

## Segmentation track
- [ ] Semantic vs. instance segmentation
- [ ] U-Net: encoder, decoder, skip connections
- [ ] TransUNet / hybrid CNN-Transformer encoders
- [ ] Losses: Dice loss, BCE + Dice
- [ ] Metrics: Dice score, IoU
- [ ] SAM (Segment Anything) & prompt-based segmentation, which helps with UltraSam

## Anomaly detection track
- [ ] Problem setup: train on normal only, detect deviations
- [ ] Reconstruction-based (autoencoders) vs. feature-embedding-based (PaDiM, PatchCore)
- [ ] Anomaly heatmaps for localization
- [ ] Metrics: AUROC, AUPRC

## Optional (lower priority, per Sir)
- [ ] RNN / LSTM basics
- [ ] Self-supervised learning (DINO), useful context for VET-DINO

## Suggested resources
- Stanford CS231n lecture notes (CNNs, training)
- *Dive into Deep Learning* (d2l.ai): CNN, attention and Transformer chapters
- Jay Alammar, *The Illustrated Transformer*
- Original papers: U-Net, ViT ("An Image is Worth 16x16 Words"), Grad-CAM
- PyTorch official tutorials: "Training a Classifier", "Transfer Learning"
