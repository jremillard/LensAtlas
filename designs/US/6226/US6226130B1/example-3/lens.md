# Zoom lens, 14 elements, 1 to 16.08 mm, f/1.65 to 2.75

- lens: US6226130B1/example-3
- source: US6226130B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 16.08
- f_number: 1.65 to 2.75
- half_field_deg: 29.5 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and 2 aspheric
surfaces. The focal length is 1 to 16.08 mm at f/1.65 to 2.75, with a half field of 29.5 to 2
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 29.5 | 0.16 | 7.04 | 3.36 | 0.932411 |
| 2 | 6.21 | not given | not given | 5.41 | 1.8 | 2.28 | 2.004955 |
| 3 | 16.08 | 2.75 | 2 | 6.89 | 0.32 | 3.35 | 0.920459 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.556 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 7.387 | 0.99 | 1.603112 / 60.7 | element 2 |
| 3 | -66.855 | 0.04 | air |  |
| 4 | 6.636 | 0.57 | 1.696797 / 55.5 | element 3 |
| 5 | 17.133 | d5 | air |  |
| 6 | 7.155 | 0.16 | 1.882997 / 40.8 | element 4 |
| 7 | 1.6 | 0.65 | air |  |
| 8 | -5.391 | 0.14 | 1.882997 / 40.8 | element 5 |
| 9 | 8.731 | 0.11 | air |  |
| 10 | 3.271 | 0.58 | 1.84666 / 23.8 | element 6 |
| 11 | -5.348 | 0.06 | air |  |
| 12 | -3.464 | 0.14 | 1.772499 / 49.6 | element 7 |
| 13 | 21.334 | d13 | air |  |
| 14 | infinity | 0.54 | air | stop |
| 15 | -6.457 | 0.14 | 1.772499 / 49.6 | element 8 |
| 16 | 4.445 | 0.42 | 1.84666 / 23.8 | element 9 |
| 17 | 60 | 0.51 | air |  |
| 18 | 7.173 | 0.85 | 1.583126 / 59.4 | element 10, asphere |
| 19 | -3.304 | 0.17 | 1.84666 / 23.8 | element 11 |
| 20 | -5.362 | d20 | air |  |
| 21 | 10.013 | 0.53 | 1.583126 / 59.4 | element 12, asphere |
| 22 | -14.51 | 0.03 | air |  |
| 23 | 4.83 | 0.18 | 1.84666 / 23.8 | element 13 |
| 24 | 2.832 | 0.92 | 1.48749 / 70.2 | element 14 |
| 25 | -10.073 | 0.35 | air |  |
| 26 | infinity | 0.35 | 1.51638 / 64.2 |  |
| 27 | infinity | 0.71 | air |  |
| 28 | infinity | 0.24 | 1.55 / 60 |  |
| 29 | infinity | 3.54 | 1.58913 / 61.2 |  |
| 30 | infinity | 0.42 | 1.52 / 64 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 1.70065 | -3.71689E-03 | 1.29974E-04 | -7.319E-05 | 1.194E-05 |
| 21 | 9.54122 | -1.84461E-03 | -8.80745E-05 | 2.61881E-05 | -4.30759E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 6.21 | mm | 0.0248 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 16.08 | mm | 0.0643 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
