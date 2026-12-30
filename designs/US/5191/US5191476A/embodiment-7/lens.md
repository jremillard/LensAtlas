# Zoom lens, 14 elements, 36.026 to 102 mm

- lens: US5191476A/embodiment-7
- source: US5191476A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.0265 to 101.9999
- f_number: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Great relative aperture zoom lens". It has 14
elements and 2 aspheric surfaces. The focal length is 36.026 to 102 mm, with a half field of 2.22
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 36.0265 | not given | not given | 1.2462 | 17.3928 | 17.5468 | 42.017269 |
| 2 | 60 | not given | not given | 13.7753 | 9.6906 | 14.827 | 51.298872 |
| 3 | 101.9999 | not given | not given | 25.4376 | 2.4544 | 14.952 | 57.549001 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.33 | 2.5 | 1.86074 / 23 | element 1 |
| 2 | 52.865 | 9.5 | 1.5168 / 64.1 | element 2 |
| 3 | 330.123 | 0.1 | air |  |
| 4 | 48.84 | 8.3 | 1.62041 / 60.1 | element 3 |
| 5 | 259.399 | d5 | air |  |
| 6 | -391.079 | 2 | 1.6968 / 55.6 | element 4, asphere |
| 7 | 19.684 | 7.5 | air |  |
| 8 | -99.21 | 3.3 | 1.7552 / 27.6 | element 5 |
| 9 | -40.125 | 2.3 | air |  |
| 10 | -23.108 | 1.8 | 1.79668 / 45.4 | element 6 |
| 11 | -180.652 | 0.1 | air |  |
| 12 | 58.321 | 7.5 | 1.72825 / 28.3 | element 7 |
| 13 | -23.773 | 1.8 | 1.84042 / 43.3 | element 8 |
| 14 | 546.477 | d14 | air |  |
| 15 | 107.76 | 5 | 1.5168 / 64.1 | element 9 |
| 16 | -71.767 | 0.2 | air |  |
| 17 | 37.536 | 11.5 | 1.51823 / 58.9 | element 10 |
| 18 | -28.551 | 2 | 1.86074 / 23 | element 11 |
| 19 | -109.923 | d19 | air |  |
| 20 | 69.668 | 6.3 | 1.79631 / 40.9 | element 12 |
| 21 | -53.656 | 0.1 | air |  |
| 22 | 57.527 | 3.5 | 1.51823 / 58.9 | element 13 |
| 23 | -216.487 | 2.8 | air |  |
| 24 | -40.485 | 2 | 1.90265 / 35.7 | element 14, asphere |
| 25 | 80.698 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.906E-06 | -8.111E-09 | 6.722E-12 | 9.364E-15 |
| 24 | 0 | -4.402E-06 | 1.305E-08 | -8.806E-11 | 2.411E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0265 | mm | 0.144 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 101.9999 | mm | 0.408 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.0195 | mm | 0.168 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.3025 | mm | 0.205 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.5552 | mm | 0.23 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 25 is printed as -80.698 and taken as 80.698. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
- Stop: the text puts it on the object side of the third lens unit in the first embodiment, and does
  not print a distance.
