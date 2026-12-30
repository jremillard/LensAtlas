# Zoom lens, 10 elements, 5.32 to 15.31 mm, f/2.57 to 4.05

- lens: US7489450B2/example-2
- source: US7489450B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.32 to 15.31
- f_number: 2.57 to 4.05
- half_field_deg: 72.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Lens unit and an image-sensing
apparatus therewith". It has 10 elements and 5 aspheric surfaces. The focal length is 5.32 to 15.31
mm at f/2.57 to 4.05, with a half field of 72.61 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 5.32 | 2.57 | 72.615 | 0.705 | 15.694 | 1.012 | 1.193463 |
| 2 | 9.3 | 3.24 | not given | 2.674 | 7.284 | 8.099 | 1.196685 |
| 3 | 15.31 | 4.05 | not given | 5.02 | 2.389 | 16.776 | 1.201838 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.175 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 7.752 | 3.518 | air |  |
| 3 | infinity | 10.4 | 1.84666 / 23.82 |  |
| 4 | infinity | 0.32 | air |  |
| 5 | 33.875 | 3.258 | 1.64769 / 33.84 | element 2 |
| 6 | -13.427 | d6 | air |  |
| 7 | -11.99 | 1.5 | 1.522 / 52.2 | element 3, asphere |
| 8 | 5.162 | 2.028 | air | asphere |
| 9 | 9.886 | 5 | 1.71736 / 29.5 | element 4 |
| 10 | 26.076 | d10 | air |  |
| 11 | infinity | 0.8 | air | stop |
| 12 | 19.398 | 4 | 1.84666 / 23.78 | element 5 |
| 13 | 10.989 | 1.288 | air |  |
| 14 | 11.847 | 3.345 | 1.48749 / 70.44 | element 6 |
| 15 | -15.384 | 0.2 | air |  |
| 16 | 6.545 | 4.078 | 1.48749 / 70.44 | element 7 |
| 17 | 9.418 | 0.01 | 1.514 / 42.83 | element 8 |
| 18 | 9.418 | 1.2 | 1.84666 / 23.78 | element 9 |
| 19 | 6.401 | d19 | air | asphere |
| 20 | 6.009 | 2.66 | 1.522 / 52.2 | element 10, asphere |
| 21 | 6.183 | 6.66 | air | asphere |
| 22 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 23 | infinity | 0.7 | air |  |
| 24 | infinity | 0.75 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 2.4300932E-04 | 1.2866981E-06 | -1.4751465E-07 | 2.4307973E-09 |
| 8 | 0 | -5.527701E-04 | -1.8402576E-05 | 3.0852912E-07 | -5.352765E-08 |
| 19 | 0 | 3.5883267E-04 | 2.6263261E-05 | -1.0573402E-06 | 1.2294987E-07 |
| 20 | 0 | 8.9103677E-05 | 2.0305702E-06 | 7.9507607E-07 | -5.7337556E-09 |
| 21 | 0 | 8.6468435E-04 | -8.8834146E-06 | 4.790794E-06 | 5.5713045E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.32 | mm | 0.0213 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.3 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 15.31 | mm | 0.0612 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
