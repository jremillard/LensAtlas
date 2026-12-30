# Miniature camera lens, 7 elements, 3.494 mm, f/1.8

- lens: US10302920B2/embodiment-4
- source: US10302920B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.494
- f_number: 1.8
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 7 elements and 12 aspheric surfaces. The focal length is 3.494 mm at
f/1.8, with a half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2625 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.83874974 | 2 | 1.702 / 41.15 | element 1, asphere |
| 2 | 5.093998161 | 4.604 | air | asphere |
| 3 | -62.47132045 | 9.008 | 2.002 / 19.32 | element 2, asphere |
| 4 | -51.49724991 | 0.2 | air | asphere |
| 5 | infinity | 0.525 | air |  |
| 6 | -8.49338434 | 3.782 | 1.497 / 81.56 | element 3, asphere |
| 7 | -4.219891859 | 0.2 | air | asphere |
| 8 | 14.73946027 | 4.956 | 1.497 / 81.56 | element 4, asphere |
| 9 | -6.43052881 | 0.2 | air | asphere |
| 10 | -80.76094682 | 4.449 | 1.497 / 81.56 | element 5, asphere |
| 11 | -6.067266679 | 0.101 | air | asphere |
| 12 | -6.432499639 | 2 | 2.002 / 19.32 | element 6, asphere |
| 13 | -161.8418547 | 0.975 | air | asphere |
| 14 | infinity | 1.2 | 1.517 / 64.13 | element 7 |
| 15 | infinity | 0.8 | air |  |
| 16 | infinity | 0.008913 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.631296E-04 | -1.544068E-07 | 0 |
| 2 | 0 | -5.562694E-04 | -9.346227E-10 | -3.849725E-17 |
| 3 | 0 | -4.17167E-04 | 1.821172E-05 | -4.532436E-07 |
| 4 | 0 | 1.620696E-03 | -1.242134E-05 | 1.397579E-05 |
| 6 | 0 | 1.021772E-03 | -1.492844E-04 | 1.119642E-05 |
| 7 | 0 | 5.79822E-04 | 2.459098E-05 | 5.600989E-07 |
| 8 | 0 | -1.141554E-03 | 2.801288E-05 | -2.012977E-07 |
| 9 | 0 | 7.890995E-04 | -1.653208E-05 | 7.993127E-07 |
| 10 | 0 | 1.764937E-03 | -2.579581E-05 | -3.217421E-07 |
| 11 | 0 | 5.240971E-04 | -2.63067E-05 | 2.372252E-06 |
| 12 | 0 | -1.59447E-03 | 1.114888E-04 | -3.65426E-07 |
| 13 | 0 | -5.248986E-04 | 8.623637E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.494 | mm | 0.014 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The F-number and the field were added in the second check from the text of the patent.
