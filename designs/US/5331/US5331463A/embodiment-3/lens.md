# Zoom lens, 15 elements, 24.5 to 76.49 mm, f/4.5 to 7.5

- lens: US5331463A/embodiment-3
- source: US5331463A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.5 to 76.49
- f_number: 4.5 to 7.5
- half_field_deg: 41.44 to 15.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 15
elements and 2 aspheric surfaces. The focal length is 24.5 to 76.49 mm at f/4.5 to 7.5, with a half
field of 41.44 to 15.79 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d24 | d29 |
|---|---|---|---|---|---|---|
| 1 | 24.5 | 4.5 | 41.44 | 0.85 | 12.83 | 9.198901 |
| 2 | 45.02 | not given | not given | 16.915 | 5.031 | 32.47339 |
| 3 | 76.49 | 7.5 | 15.79 | 22.361 | 0.51 | 69.736235 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.5532 | 1.2 | 1.6935 / 53.23 | element 1 |
| 2 | 27.7448 | 11.655 | air |  |
| 3 | -91.4665 | 1.2066 | 1.7847 / 26.22 | element 2 |
| 4 | -303.5278 | 0.15 | air |  |
| 5 | 39.5053 | 3.05 | 1.58913 / 60.97 | element 3 |
| 6 | 72.7943 | 0.15 | air |  |
| 7 | 37.1151 | 5.02 | 1.60311 / 60.7 | element 4 |
| 8 | -206.3245 | d8 | air |  |
| 9 | 57.4357 | 1 | 1.6779 / 55.33 | element 5 |
| 10 | 16.3022 | 1.5109 | air | asphere |
| 11 | 36.9971 | 2.764 | 1.72151 / 29.24 | element 6 |
| 12 | -33.4657 | 1.1015 | air |  |
| 13 | -23.8559 | 1.11 | 1.834 / 37.16 | element 7 |
| 14 | -125.8813 | 4.7035 | air |  |
| 15 | infinity | 3.4988 | air | stop |
| 16 | -21.5971 | 2.13 | 1.4645 / 65.94 | element 8 |
| 17 | -22.7796 | 3.9083 | air |  |
| 18 | -54.9728 | 2.5 | 1.51821 / 65.04 | element 9 |
| 19 | -18.0505 | 0.12 | air |  |
| 20 | 52.5661 | 0.85 | 1.84666 / 23.78 | element 10 |
| 21 | 21.2304 | 4 | 1.56873 / 63.16 | element 11 |
| 22 | -58.4819 | 0.895 | air |  |
| 23 | 70.2181 | 2.5 | 1.7725 / 49.66 | element 12 |
| 24 | -204.8691 | d24 | air |  |
| 25 | -76.958 | 3.317 | 1.74 / 28.29 | element 13 |
| 26 | -25.1526 | 1.2613 | air |  |
| 27 | -19.5931 | 0.36 | 1.52492 / 51.77 | element 14, asphere |
| 28 | -23.2468 | 1.32 | 1.7725 / 49.66 | element 15 |
| 29 | 35.1917 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.5173E-05 | 1.8351E-07 | -1.0833E-09 | 2.849E-11 |
| 27 | 0 | 2.2735E-05 | 2.9706E-08 | -3.021E-10 | 8.3428E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.5 | mm | 0.098 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 45.02 | mm | 0.18 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 76.49 | mm | 0.306 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
