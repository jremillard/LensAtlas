# Zoom lens, 8 elements, 39.18 to 174.83 mm, f/5.76 to 13.6

- lens: US6940663B2/example-5
- source: US6940663B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.18 to 174.83
- f_number: 5.76 to 13.6
- half_field_deg: 28.9 to 7.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements and 4
aspheric surfaces. The focal length is 39.18 to 174.83 mm at f/5.76 to 13.6, with a half field of
28.9 to 7.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.18 | 5.76 | 28.9 | 1.97 | 13.09 | 9.753902 |
| 2 | 82.93 | not given | not given | 10.09 | 4.97 | 37.635634 |
| 3 | 174.83 | 13.6 | 7.05 | 14.7 | 0.36 | 95.026532 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -70.593 | 0.9 | 1.84666 / 23.8 | element 1 |
| 2 | -128.524 | 0.15 | air |  |
| 3 | 18.056 | 2.4 | 1.48749 / 70.2 | element 2 |
| 4 | 72.766 | d4 | air |  |
| 5 | -99.5 | 1.3 | 1.805181 / 25.4 | element 3 |
| 6 | -40.39 | 0.7 | 1.834807 / 42.7 | element 4 |
| 7 | -53.667 | 2.21 | air |  |
| 8 | -14.202 | 0.8 | 1.834 / 37.2 | element 5 |
| 9 | -40.691 | 2.16 | air |  |
| 10 | infinity | 1.2 | air | stop |
| 11 | 25.132 | 3 | 1.51633 / 64.1 | element 6, asphere |
| 12 | -15.614 | d12 | air | asphere |
| 13 | -129.309 | 2.9 | 1.58306 / 30.2 | element 7, asphere |
| 14 | -34.181 | 2.31 | air | asphere |
| 15 | -11.774 | 1.2 | 1.712995 / 53.9 | element 8 |
| 16 | 422.631 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 11.5856 | 1.89321E-05 | 2.35471E-06 | -4.82828E-08 | 2.6676E-09 |
| 12 | -0.414522 | 1.59175E-04 | 4.27353E-06 | -9.32039E-08 | 4.56052E-09 |
| 13 | 37.2751 | -2.09291E-05 | 8.79812E-07 | -1.23836E-08 | -1.76404E-11 |
| 14 | 1.68201 | -1.00645E-04 | 4.08676E-07 | -7.88733E-10 | -1.24762E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.18 | mm | 0.157 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 82.93 | mm | 0.332 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 174.83 | mm | 0.699 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The formula of the asphere is printed with "D h^7"; this is taken as a misprint of h^8, since all
  its other powers are even.
