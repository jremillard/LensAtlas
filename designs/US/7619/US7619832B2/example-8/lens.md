# Zoom lens, 6 elements, 6.54 to 11.78 mm, f/3.55 to 4.81

- lens: US7619832B2/example-8
- source: US7619832B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.54 to 11.78
- f_number: 3.55 to 4.81
- half_field_deg: 28.5 to 16.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Imaging apparatus". It has 6 elements and 3
aspheric surfaces. The focal length is 6.54 to 11.78 mm at f/3.55 to 4.81, with a half field of 28.5
to 16.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 6.54 | 3.55 | 28.5 | 8.03 | 5 | 3.702467 |
| 2 | 9.81 | not given | not given | 2.74 | 7.37 | 3.699578 |
| 3 | 11.78 | 4.81 | 16.75 | 0.98 | 8.79 | 3.697423 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -152.692 | 1 | 1.6968 / 55.5 | element 1 |
| 2 | 46.6 | 14.08 | air |  |
| 3 | -10.328 | 1.4 | 1.84666 / 23.9 | element 2, asphere |
| 4 | -8.641 | 0.7 | 1.48749 / 70.2 | element 3 |
| 5 | 42.143 | d5 | air |  |
| 6 | infinity | 0.3 | air | stop |
| 7 | 4.336 | 2.2 | 1.7432 / 49.3 | element 4, asphere |
| 8 | -13.726 | 0.3 | air | asphere |
| 9 | -8.245 | 0.6 | 1.69895 / 30.1 | element 5 |
| 10 | 4.277 | 0.24 | air |  |
| 11 | 7.72 | 1.7 | 1.60311 / 60.6 | element 6 |
| 12 | -16.517 | d12 | air |  |
| 13 | infinity | 1.25 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.636822 | -7.06419E-05 | -6.56359E-06 | 1.58657E-07 | 5.20652E-10 |
| 7 | -0.112637 | 3.20201E-04 | 4.6114E-04 | -1.2542E-04 | 1.74047E-05 |
| 8 | 1.18881 | 2.34714E-03 | 2.1046E-04 | -4.0398E-05 | 1.65917E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.54 | mm | 0.0262 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 9.81 | mm | 0.0392 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 11.78 | mm | 0.0471 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
