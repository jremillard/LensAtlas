# Zoom lens, 20 elements, 1 to 19.5 mm, f/1.85 to 2.85

- lens: US6002528A/embodiment-4
- source: US6002528A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.5
- f_number: 1.85 to 2.85
- half_field_deg: 30.05 to 1.7
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 20 elements with spherical
surfaces only. The focal length is 1 to 19.5 mm at f/1.85 to 2.85, with a half field of 30.05 to 1.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- Object at infinity.
- Stop: surface 19.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d18 | d39 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.05 | 0.07 | 5.66 | 0.54 | 1.032276 |
| 2 | 4.09 | not given | not given | 3.79 | 1.41 | 1.07 | 1.034126 |
| 3 | 19.5 | 2.85 | 1.7 | 5.48 | 0.66 | 0.12 | 1.024674 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.987 | 0.23 | 1.81265 / 25.4 | element 1 |
| 2 | 9.229 | 1.11 | 1.48915 / 70.2 | element 2 |
| 3 | -43.027 | 0.81 | air |  |
| 4 | 10.232 | 0.77 | 1.59446 / 68.3 | element 3 |
| 5 | -239.6 | 0.02 | air |  |
| 6 | 6.394 | 0.69 | 1.65425 / 58.5 | element 4 |
| 7 | 16.227 | d7 | air |  |
| 8 | 13.666 | 0.08 | 1.88814 / 40.8 | element 5 |
| 9 | 1.79 | 0.5 | air |  |
| 10 | -4.884 | 0.07 | 1.82017 / 46.6 | element 6 |
| 11 | 3.329 | 0.21 | air |  |
| 12 | 3.029 | 0.55 | 1.81264 / 25.4 | element 7 |
| 13 | -3.061 | 0.04 | air |  |
| 14 | -2.652 | 0.07 | 1.79196 / 47.4 | element 8 |
| 15 | 18.278 | d15 | air |  |
| 16 | -3.054 | 0.08 | 1.74679 / 49.3 | element 9 |
| 17 | 3.855 | 0.37 | 1.85501 / 23.9 | element 10 |
| 18 | 42.16 | d18 | air |  |
| 19 | infinity | 0.19 | air | stop |
| 20 | infinity | 0.38 | 1.72793 / 38 | element 11 |
| 21 | -4.964 | 0.02 | air |  |
| 22 | 17.349 | 0.4 | 1.51314 / 60.5 | element 12 |
| 23 | -6.835 | 0.02 | air |  |
| 24 | 4.386 | 0.86 | 1.48915 / 70.2 | element 13 |
| 25 | -3.578 | 0.17 | 1.83932 / 37.2 | element 14 |
| 26 | 18.414 | 2.32 | air |  |
| 27 | 12.129 | 0.65 | 1.50349 / 56.4 | element 15 |
| 28 | -4.71 | 0.02 | air |  |
| 29 | 8.494 | 0.15 | 1.83932 / 37.2 | element 16 |
| 30 | 2.185 | 0.75 | 1.50349 / 56.4 | element 17 |
| 31 | 33.862 | 0.02 | air |  |
| 32 | 6.432 | 0.8 | 1.51825 / 64.2 | element 18 |
| 33 | -2.576 | 0.15 | 1.80811 / 46.6 | element 19 |
| 34 | 11.174 | 0.03 | air |  |
| 35 | 4.646 | 0.71 | 1.50349 / 56.4 | element 20 |
| 36 | -3.913 | 0.53 | air |  |
| 37 | infinity | 3.16 | 1.60718 / 38 |  |
| 38 | infinity | 1.71 | 1.51825 / 64.2 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 4.09 | mm | 0.0164 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 19.5 | mm | 0.078 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent does not say for which light it is. All 17 glasses are in the glass catalogs
  with this index at the e line (546.1 nm), none at the d line: 1.48915 is the glass with 1.48749 at
  the d line.
