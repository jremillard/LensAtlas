# Camera lens, 5 elements, 5.96 mm, f/3.19

- lens: US6747814B2/table-8
- source: US6747814B2
- example: Table 8, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.96
- f_number: 3.19
- half_field_deg: 30.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nidec Copal Corporation from the patent "Wide-angle lens". It has 5 elements and 2
aspheric surfaces. The focal length is 5.96 mm at f/3.19, with a half field of 30.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.101 | 0.85 | 1.69680 / 55.5 | element 1 |
| 2 | 3.302 | 0.4 | air |  |
| 3 | 15.835 | 1.7 | 1.84666 / 23.8 | element 2 |
| 4 | -9.729 | 0.6 | air |  |
| 5 | infinity | 1.1 | air | stop |
| 6 | -3.302 | 0.7 | 1.84666 / 23.8 | element 3 |
| 7 | 7.605 | 2.5 | 1.74330 / 49.2 | element 4 |
| 8 | -3.557 | 0.15 | air |  |
| 9 | 9.835 | 1.9 | 1.60602 / 57.4 | element 5, asphere |
| 10 | -36.51 | 5.037 | air | asphere |
| 11 | infinity | 2.254 | 1.51680 / 64.2 |  |
| 12 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.04134 | -1.23947E-03 | 3.51236E-05 | 3.55366E-06 | 4.5074E-07 |
| 10 | 36.83534 | -3.89469E-04 | -2.89693E-05 | 1.17216E-05 | -3.75712E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.96 | mm | 0.0238 | printed | lens table of Table 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.00 | mm | 0.02 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The image distance fits the printed back focus of 7.52 mm, converted to air, as well.
- As printed, rays at the edge of the picture spread over about 0.09 mm. With G (A10) of surface 9
  ten times smaller or zero the picture is sharp (0.01 mm), so this number is probably a misprint.
  It is kept as printed, because the right value is not known.
