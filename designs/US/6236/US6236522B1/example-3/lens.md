# Zoom lens, 5 elements, 39.124 to 87.052 mm, f/4.63 to 7.65

- lens: US6236522B1/example-3
- source: US6236522B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.124 to 87.052
- f_number: 4.63 to 7.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Photographic optical system". It has 5
elements and 2 aspheric surfaces. The focal length is 39.124 to 87.052 mm at f/4.63 to 7.65. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 39.124 | 4.635 | not given | 4 | 15.737 | 9.192911 |
| 2 | 58.371 | 6.029 | not given | 11.425 | 7.673 | 24.803419 |
| 3 | 87.052 | 7.649 | not given | 18.798 | 1.2 | 45.376502 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.4762 | 3.5 | 1.72916 / 54.68 | element 1 |
| 2 | 59.0578 | 1.5 | 1.84666 / 23.78 | element 2 |
| 3 | 30.0375 | d3 | air |  |
| 4 | infinity | 2 | air | stop |
| 5 | -9.5193 | 1.5 | 1.58144 / 40.75 | element 3 |
| 6 | -11.7749 | 0.15 | air |  |
| 7 | 102.6186 | 5.929 | 1.34 / 90 | element 4 |
| 8 | -11.0977 | d8 | air | asphere |
| 9 | -13.2692 | 1.8 | 1.34 / 90 | element 5, asphere |
| 10 | 71.9123 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.3343 | 1.3498E-04 | 1.2941E-06 | -1.5128E-08 | 3.0562E-10 |
| 9 | -0.0037 | 7.5834E-05 | 6.6211E-07 | -4.4988E-09 | 1.8402E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.124 | mm | 0.156 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.193 | mm | 0.0368 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 58.371 | mm | 0.233 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.804 | mm | 0.0992 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 87.052 | mm | 0.348 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.376 | mm | 0.182 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
