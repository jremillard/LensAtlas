# Rigid endoscope with five relay lenses and eyepiece, objective 1.155 mm

- lens: US4025155A/embodiment
- source: US4025155A
- example: Embodiment in text.md
- type: endoscope with relay lenses
- elements: 33
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A complete rigid endoscope by Olympus Optical Co., Ltd. from the patent "Image-transmitting optical
system": objective (surfaces 1 to 8), field lenses and relay lenses with thick glass rods with flat
ends between them, and an eyepiece (surfaces 54 to 58). The glass rods reduce the curvature of field
and let more light through.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.8061 / 40.92 | element 1 |
| 2 | 0.733 | 0.5 | air |  |
| 3 | infinity | 2.6 | 1.7859 / 44.1 | element 2 |
| 4 | infinity | 0.83 | 1.8061 / 40.92 | element 3 |
| 5 | -1.842 | 0.2 | air |  |
| 6 | -14.765 | 1.45 | 1.67 / 57.33 | element 4 |
| 7 | -1.018 | 0.36 | 1.7847 / 25.71 | element 5 |
| 8 | -2.831 | 1.16 | air |  |
| 9 | 3.856 | 6 | 1.5163 / 64.15 | element 6 |
| 10 | -3.856 | 1.3 | air |  |
| 11 | infinity | 24 | 1.5163 / 64.15 | element 7 |
| 12 | infinity | 1 | air |  |
| 13 | 8.084 | 1 | 1.6989 / 30.12 | element 8 |
| 14 | 3.399 | 3 | 1.589 / 48.6 | element 9 |
| 15 | -13.78 | 1 | air |  |
| 16 | infinity | 24 | 1.5163 / 64.15 | element 10 |
| 17 | infinity | 1.05 | air |  |
| 18 | 10.105 | 6 | 1.5163 / 64.15 | element 11 |
| 19 | -10.105 | 1.4 | air |  |
| 20 | infinity | 24 | 1.5163 / 64.15 | element 12 |
| 21 | infinity | 1.39 | air |  |
| 22 | 8.084 | 1 | 1.6989 / 30.12 | element 13 |
| 23 | 3.399 | 3 | 1.589 / 48.6 | element 14 |
| 24 | -13.78 | 1 | air |  |
| 25 | infinity | 24 | 1.5163 / 64.15 | element 15 |
| 26 | infinity | 1.05 | air |  |
| 27 | 10.105 | 6 | 1.5163 / 64.15 | element 16 |
| 28 | -10.105 | 1.4 | air |  |
| 29 | infinity | 24 | 1.5163 / 64.15 | element 17 |
| 30 | infinity | 1.39 | air |  |
| 31 | 8.084 | 1 | 1.6989 / 30.12 | element 18 |
| 32 | 3.399 | 3 | 1.589 / 48.6 | element 19 |
| 33 | -13.78 | 1 | air |  |
| 34 | infinity | 24 | 1.5163 / 64.15 | element 20 |
| 35 | infinity | 1.05 | air |  |
| 36 | 10.105 | 6 | 1.5163 / 64.15 | element 21 |
| 37 | -10.105 | 1.4 | air |  |
| 38 | infinity | 24 | 1.5163 / 64.15 | element 22 |
| 39 | infinity | 1.39 | air |  |
| 40 | 8.084 | 1 | 1.6989 / 30.12 | element 23 |
| 41 | 3.399 | 3 | 1.589 / 48.6 | element 24 |
| 42 | -13.78 | 1 | air |  |
| 43 | infinity | 24 | 1.5163 / 64.15 | element 25 |
| 44 | infinity | 1.05 | air |  |
| 45 | 10.105 | 6 | 1.5163 / 64.15 | element 26 |
| 46 | -10.105 | 1.4 | air |  |
| 47 | infinity | 24 | 1.5163 / 64.15 | element 27 |
| 48 | infinity | 1.39 | air |  |
| 49 | 8.084 | 1 | 1.6989 / 30.12 | element 28 |
| 50 | 3.399 | 3 | 1.589 / 48.6 | element 29 |
| 51 | -13.78 | 1 | air |  |
| 52 | infinity | 16.18 | 1.5163 / 64.15 | element 30 |
| 53 | infinity | 3.58 | air |  |
| 54 | -67.722 | 1 | 1.51633 / 64.1 | element 31 |
| 55 | 12.798 | 15.33 | air |  |
| 56 | 8.701 | 0.8 | 1.78472 / 25.7 | element 32 |
| 57 | 4.339 | 2.6 | 1.58904 / 53.3 | element 33 |
| 58 | -12.162 |  | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_a | focal length of everything in front of the eyepiece | surfaces 1 to 53 | 1.155 | mm | 0.005 | printed | text.md, below the table: f |
| f_b | focal length of the eyepiece | surfaces 54 to 58 | 8.918 | mm | 0.01 | printed | text.md, below the table: f_e |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius r28 is printed as +10.105. Used: -10.105, as for the four identical relay lenses (r19, r37,
  r46). With it each picture in the chain falls into the middle of its field lens and the light
  leaves the eyepiece parallel.
- The label of radius r32 is damaged in the text ("r_= 3.399").
- The picture is turned upside down by the objective and by each relay, so the focal length up to
  the last picture has a minus sign when calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
