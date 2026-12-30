# Zoom lens, 17 elements, 36 to 131.5 mm, f/4.6 to 5.8

- lens: US5241420A/embodiment-8
- source: US5241420A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 131.5
- f_number: 4.6 to 5.8
- half_field_deg: 30.9 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 17 elements and
one aspheric surface. The focal length is 36 to 131.5 mm at f/4.6 to 5.8, with a half field of 30.9
to 9.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d30 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 4.6 | 30.9 | 0.676 | 17.601 | 8.849 | 9.098 | 38.001017 |
| 2 | 68.8 | not given | not given | 13.215 | 8.776 | 3.821 | 22.26 | 38.907241 |
| 3 | 131.5 | 5.8 | 9.3 | 26.396 | 1.37 | 0.461 | 27.431 | 42.300858 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.1754 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 43.214 | 5.65 | 1.60311 / 60.7 | element 2 |
| 3 | 1040.67 | 0.14 | air |  |
| 4 | 34.5606 | 3.7 | 1.48749 / 70.2 | element 3 |
| 5 | 74.8048 | d5 | air |  |
| 6 | 39.6311 | 0.9906 | 1.7725 / 49.66 | element 4 |
| 7 | 14.2966 | 5.4894 | air |  |
| 8 | -140.2604 | 1 | 1.7725 / 49.66 | element 5 |
| 9 | 43.5522 | 0.2161 | air |  |
| 10 | 24.1347 | 3.382 | 1.84666 / 23.78 | element 6 |
| 11 | -133.317 | 1.1813 | air |  |
| 12 | -35.8078 | 1.1421 | 1.7725 / 49.66 | element 7 |
| 13 | -1314.568 | 0.4611 | air |  |
| 14 | -76.1812 | 0.9953 | 1.56883 / 56.34 | element 8, asphere |
| 15 | 83.8345 | d15 | air |  |
| 16 | infinity | 1.0994 | air | stop |
| 17 | 43.09 | 2.4154 | 1.713 / 53.84 | element 9 |
| 18 | -79.6829 | 0.0796 | air |  |
| 19 | 42.9463 | 2.449 | 1.50378 / 66.81 | element 10 |
| 20 | -59.8975 | 0.479 | air |  |
| 21 | -31.3533 | 1.2574 | 1.80518 / 25.43 | element 11 |
| 22 | 293.6913 | d22 | air |  |
| 23 | 53.8701 | 2.4878 | 1.74 / 28.29 | element 12 |
| 24 | -74.2982 | 0.3919 | air |  |
| 25 | 53.997 | 1.9863 | 1.80518 / 25.43 | element 13 |
| 26 | 20.8593 | 2.1653 | air |  |
| 27 | -2370.0809 | 2.3787 | 1.48749 / 70.2 | element 14 |
| 28 | -34.2604 | 0.2693 | air |  |
| 29 | 19.4728 | 2.6341 | 1.53996 / 59.57 | element 15 |
| 30 | 21.6198 | d30 | air |  |
| 31 | 62.845 | 3.279 | 1.62004 / 36.25 | element 16 |
| 32 | -573.3112 | 1.2338 | air |  |
| 33 | -56.894 | 1.8332 | 1.8061 / 40.95 | element 17 |
| 34 | -819.8327 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | 6.9182E-06 | 1.4743E-08 | 4.6809E-10 | -8.2329E-12 | 3.1735E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 68.8 | mm | 0.275 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 131.5 | mm | 0.526 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 130.72). The
  patent means something else, or the number was misread.
- Misprint corrected: the radius of surface 11 is printed as -1333.17 and taken as -133.317. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
