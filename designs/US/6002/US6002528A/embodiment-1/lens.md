# Zoom lens, 20 elements, 1 to 12.6 mm, f/1.85 to 2

- lens: US6002528A/embodiment-1
- source: US6002528A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.6
- f_number: 1.85 to 2
- half_field_deg: 30.05 to 2.63
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 20 elements with spherical
surfaces only. The focal length is 1 to 12.6 mm at f/1.85 to 2, with a half field of 30.05 to 2.63
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- Object at infinity.
- Stop: surface 18.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d17 | d38 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.05 | 0.07 | 4.85 | 0.21 | 0.58947 |
| 2 | 3.25 | not given | not given | 3.1 | 1.39 | 0.64 | 0.589662 |
| 3 | 12.6 | 2 | 2.63 | 4.81 | 0.16 | 0.15 | 0.600847 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.249 | 0.23 | 1.81265 / 25.4 | element 1 |
| 2 | 9.936 | 1.19 | 1.48915 / 70.2 | element 2 |
| 3 | -29.034 | 0.67 | air |  |
| 4 | 12.061 | 0.86 | 1.62287 / 60.3 | element 3 |
| 5 | -40.202 | 0.02 | air |  |
| 6 | 5.584 | 0.68 | 1.65425 / 58.5 | element 4 |
| 7 | 13.052 | d7 | air |  |
| 8 | 8.376 | 0.11 | 1.88814 / 40.8 | element 5 |
| 9 | 1.975 | 0.42 | air |  |
| 10 | 17.743 | 0.08 | 1.80811 / 46.6 | element 6 |
| 11 | 5.523 | 0.46 | air |  |
| 12 | -1.944 | 0.08 | 1.77621 / 49.6 | element 7 |
| 13 | 4.995 | 0.33 | 1.93306 / 21.3 | element 8 |
| 14 | -5.197 | d14 | air |  |
| 15 | -2.759 | 0.09 | 1.77621 / 49.6 | element 9 |
| 16 | 3.082 | 0.36 | 1.81265 / 25.4 | element 10 |
| 17 | -82.751 | d17 | air |  |
| 18 | infinity | 0.19 | air | stop |
| 19 | 23.259 | 0.37 | 1.72793 / 38 | element 11 |
| 20 | -4.709 | 0.02 | air |  |
| 21 | 6.634 | 0.37 | 1.62032 / 63.4 | element 12 |
| 22 | -10.879 | 0.02 | air |  |
| 23 | 4.794 | 0.61 | 1.48915 / 70.2 | element 13 |
| 24 | -3.509 | 0.17 | 1.83932 / 37.2 | element 14 |
| 25 | 15.564 | 1.58 | air |  |
| 26 | -105.908 | 0.35 | 1.50349 / 56.4 | element 15 |
| 27 | -4.869 | 0.02 | air |  |
| 28 | 71.845 | 0.15 | 1.83832 / 37.2 | element 16 |
| 29 | 1.78 | 0.78 | 1.50349 / 56.4 | element 17 |
| 30 | -7.213 | 0.02 | air |  |
| 31 | 5.514 | 0.82 | 1.51825 / 64.2 | element 18 |
| 32 | -1.967 | 0.15 | 1.80811 / 46.6 | element 19 |
| 33 | -29.013 | 0.03 | air |  |
| 34 | 9.06 | 0.74 | 1.50349 / 56.4 | element 20 |
| 35 | -2.442 | 0.53 | air |  |
| 36 | infinity | 3.16 | 1.60718 / 38 |  |
| 37 | infinity | 1.71 | 1.51825 / 64.2 |  |
| 38 | infinity | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 3.25 | mm | 0.013 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 12.6 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent does not say for which light it is. 14 of the 15 glasses are in the glass
  catalogs with this index at the e line (546.1 nm), none at the d line: 1.48915 is the glass with
  1.48749 at the d line.
