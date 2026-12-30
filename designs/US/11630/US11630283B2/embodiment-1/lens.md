# Miniature camera lens, 6 elements, 6.13 mm

- lens: US11630283B2/embodiment-1
- source: US11630283B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.13
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 6.13 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.07.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | 0 in the patent, stop |
| 2 | 1.9042 | 0.8703 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -35.5909 | 0.1 | air | 2 in the patent, asphere |
| 4 | 7.3528 | 0.2598 | 1.68 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 3.0674 | 0.5538 | air | 4 in the patent, asphere |
| 6 | 6.1984 | 0.6038 | 1.54 / 55.7 | 5 in the patent, element 3, asphere |
| 7 | 3.9307 | 0.3659 | air | 6 in the patent, asphere |
| 8 | 5.4796 | 0.2537 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 5.3343 | 0.6943 | air | 8 in the patent, asphere |
| 10 | 4.3239 | 0.3188 | 1.54 / 55.7 | 9 in the patent, element 5, asphere |
| 11 | 1.7893 | 0.3416 | air | 10 in the patent, asphere |
| 12 | 23.1951 | 0.8507 | 1.68 / 19.2 | 11 in the patent, element 6, asphere |
| 13 | -149.5133 | 0.1 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.4133 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0588 | -0.0030735 | 0.00083886 | -0.00032023 | -0.010327 | 0.020588 | -0.01817 | 0.008371 | -0.0019391 | 0.00017522 |
| 3 | 0 | 0.036958 | -0.052383 | 0.03165 | 0.045186 | -0.097604 | 0.078565 | -0.032874 | 0.0070414 | -0.00060868 |
| 4 | -12.169 | 0.0094064 | -0.014991 | -0.099441 | 0.40224 | -0.62289 | 0.52336 | -0.25138 | 0.064845 | -0.0069718 |
| 5 | 0 | -0.025637 | 0.075971 | -0.31562 | 0.90513 | -1.4242 | 1.3217 | -0.72196 | 0.21415 | -0.026555 |
| 6 | 6.7955 | -0.01331 | -0.018749 | 0.2121 | -0.54697 | 0.88032 | -0.88833 | 0.54579 | -0.18657 | 0.027226 |
| 7 | 0 | -0.074375 | 0.057982 | -0.10353 | 0.24048 | -0.35628 | 0.30253 | -0.14123 | 0.029003 | -0.00074258 |
| 8 | 0 | -0.20302 | -0.053386 | 0.19761 | -0.47252 | 0.68518 | -0.524 | 0.11995 | 0.063379 | -0.027946 |
| 9 | 0 | -0.17217 | 0.040416 | -0.035664 | 0.095485 | -0.090377 | 0.045832 | -0.019117 | 0.0097436 | -0.0024083 |
| 10 | 0 | -0.39048 | 0.34705 | 0.16512 | -2.1423 | 5.069 | -6.4324 | 4.7302 | -1.6231 | -0.35606 |
| 11 | -1 | -0.43315 | 0.6416 | -0.76647 | 0.48648 | 0.068963 | -0.4551 | 0.46918 | -0.28042 | 0.11128 |
| 12 | 0 | -0.12059 | 0.13991 | 0.015745 | -0.22665 | 0.30161 | -0.22698 | 0.11425 | -0.040524 | 0.010285 |
| 13 | 0 | -0.13622 | 0.15364 | -0.18494 | 0.21387 | -0.18693 | 0.11493 | -0.049824 | 0.015388 | -0.0033947 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.13 | mm | 0.12 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 6.025 mm and the patent prints 6.13. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- The printed aspheric terms end at the 20th order, but their contributions at the edge of the
  surfaces are still large and change their sign from one to the next: the higher terms are missing
  in the patent. Real rays focus only near the middle of the pupil or of the field; the outer rays
  can not be used.
