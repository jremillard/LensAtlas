# Zoom lens, 11 elements, 16.146 to 53.843 mm, f/3.65 to 5.74

- lens: US8705180B2/embodiment-5
- source: US8705180B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.146 to 53.843
- f_number: 3.65 to 5.74
- half_field_deg: 41.5 to 14.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, imaging device and information
device". It has 11 elements and 6 aspheric surfaces. The focal length is 16.146 to 53.843 mm at
f/3.65 to 5.74, with a half field of 41.5 to 14.87 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d17 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.1459 | 3.65 | 41.5 | 0.47981 | 3.46925 | 18.75306 | 6.1318 | 27.35054 | 0.50001 |
| 2 | 29.4838 | not given | not given | 8.94913 | 3.31521 | 8.22939 | 2.96958 | 39.92413 | 0.500003 |
| 3 | 53.8434 | 5.74 | 14.87 | 23.54063 | 4.34035 | 2.59987 | 1.64988 | 52.30469 | 0.499987 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.03179 | 1.30005 | 1.84666 / 23.78 | element 1 |
| 2 | 31.2294 | 5.51888 | 1.7725 / 49.6 | element 2 |
| 3 | 152.04501 | d3 | air |  |
| 4 | 51.0712 | 0.97002 | 2.001 / 29.13 | element 3 |
| 5 | 10.77721 | 6.63709 | air |  |
| 6 | -42.16678 | 0.79999 | 1.7703 / 47.4 | element 4, asphere |
| 7 | 38.75553 | 0.96368 | air | asphere |
| 8 | 30.38725 | 4.33203 | 1.84666 / 23.78 | element 5 |
| 9 | -29.02408 | d9 | air |  |
| 10 | -21.91807 | 0.8 | 1.6485 / 53.02 | element 6 |
| 11 | -79.56447 | d11 | air |  |
| 12 | infinity | 1.44994 | air | stop |
| 13 | 18.62497 | 4.02774 | 1.51633 / 64.06 | element 7, asphere |
| 14 | -25.81393 | 0.09995 | air | asphere |
| 15 | 20.81187 | 4.01271 | 1.51742 / 52.43 | element 8 |
| 16 | -19.74213 | 1.44999 | 1.834 / 37.16 | element 9 |
| 17 | 19.22015 | d17 | air |  |
| 18 | 20.95766 | 5.30002 | 1.58913 / 61.15 | element 10, asphere |
| 19 | -22.01066 | 0.10001 | air | asphere |
| 20 | 42.3606 | 0.79999 | 1.90366 / 31.32 | element 11 |
| 21 | 16.4455 | d21 | air |  |
| 22 | infinity | 0.7 | 1.5377 / 66.6 |  |
| 23 | infinity | 1.5 | air |  |
| 24 | infinity | 0.7 | 1.5 / 64 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 5.52979E-05 | -1.46723E-06 | 1.40955E-08 | -5.75258E-11 |
| 7 | 0 | 3.02092E-05 | -1.53901E-06 | 1.44769E-08 | -6.26901E-11 |
| 13 | 0 | -8.40542E-06 | -4.37152E-07 | 1.0374E-08 | -2.45238E-10 |
| 14 | 0 | 2.47361E-05 | -6.21729E-07 | 1.3769E-08 | -2.72842E-10 |
| 18 | -0.92674 | -1.83059E-05 | -3.30349E-08 | -2.28321E-09 | -6.15846E-13 |
| 19 | 0 | 3.19375E-05 | 3.31577E-08 | -2.88956E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.1459 | mm | 0.0646 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 29.4838 | mm | 0.118 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 53.8434 | mm | 0.215 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
