# Zoom lens, 12 elements, 6.36 to 60 mm, f/2.8 to 5.2

- lens: US7251081B2/example-3
- source: US7251081B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.36 to 60
- f_number: 2.8 to 5.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 6.36 to 60 mm at f/2.8 to 5.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.36 | 2.8 | not given | 1.5322 | 23.54899 | 8.21038 | 2.38936 | 1.716059 |
| 2 | 28 | not given | not given | 15.54518 | 7.89879 | 4.01207 | 16.12178 | 1.716053 |
| 3 | 60 | 5.2 | not given | 22.13202 | 2.9211 | 3.22481 | 22.9406 | 1.71608 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.2981 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 27.877 | 3.4 | 1.696797 / 55.53 | element 2 |
| 3 | -609.3584 | 0.1 | air |  |
| 4 | 28.619 | 2.3 | 1.49782 / 82.56 | element 3 |
| 5 | 54.371 | d5 | air |  |
| 6 | -131.5016 | 1.2 | 1.882997 / 40.76 | element 4 |
| 7 | 8.5445 | 2.8 | air |  |
| 8 | -15.3114 | 1.1 | 1.5168 / 64.1 | element 5, asphere |
| 9 | 11.6111 | 2.3 | 1.808095 / 22.76 | element 6 |
| 10 | -294.9826 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 13.7503 | 2.3 | 1.5168 / 64.1 | element 7 |
| 13 | -21.4402 | 1.9 | air |  |
| 14 | -11.5906 | 1.1 | 1.84666 / 23.78 | element 8 |
| 15 | -27.8389 | d15 | air |  |
| 16 | 103.909 | 2.2 | 1.80432 / 40.87 | element 9 |
| 17 | -15.3357 | 0.1 | air | asphere |
| 18 | 7.3456 | 3.6 | 1.49782 / 82.56 | element 10 |
| 19 | -16.7571 | 1.1 | 1.882997 / 40.76 | element 11 |
| 20 | 8.0735 | d20 | air |  |
| 21 | 34.7963 | 1.9 | 1.531717 / 48.84 | element 12 |
| 22 | -56.1513 | 5.2 | air |  |
| 23 | infinity | 1.6 | 1.54437 / 70.51 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 8 | -2.4873 | -4.7138E-07 | 2.0348E-08 |
| 17 | -0.9252 | 1.3938E-08 | -1.0326E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.36 | mm | 0.0254 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
