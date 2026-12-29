# Zoom lens, 8 elements, 5.5 to 16.5 mm, f/2.55 to 5.05

- lens: US6888683B2/example-2
- source: US6888683B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 16.5
- f_number: 2.55 to 5.05
- half_field_deg: 35.35 to 13.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera". It has 8 elements and
2 aspheric surfaces. The focal length is 5.5 to 16.5 mm at f/2.55 to 5.05, with a half field of
35.35 to 13.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.5 | 2.55 | 35.35 | 14.16 | 5 | 1 | 1.486673 |
| 2 | 10.14 | not given | not given | 5.41 | 5.82 | 8.36 | 1.479921 |
| 3 | 16.5 | 5.05 | 13.3 | 1.41 | 1.2 | 18.44 | 1.476706 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.871 | 0.8 | 1.7433 / 49.3 | element 1, asphere |
| 2 | 7.483 | 1.57 | air |  |
| 3 | 33.658 | 0.8 | 1.804 / 46.6 | element 2 |
| 4 | 8.073 | 2.14 | air |  |
| 5 | 11.586 | 1.61 | 1.846659 / 23.8 | element 3 |
| 6 | 35.803 | d6 | air |  |
| 7 | 7.04 | 2.08 | 1.696797 / 55.5 | element 4 |
| 8 | 55.063 | 1.2 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 8.72 | 1.47 | 1.7433 / 49.2 | element 5, asphere |
| 11 | 38.584 | 0.7 | 1.84666 / 23.8 | element 6 |
| 12 | 5.563 | d12 | air |  |
| 13 | 14.954 | 1.57 | 1.48749 / 70.2 | element 7 |
| 14 | -70.426 | d14 | air |  |
| 15 | 10.861 | 2.3 | 1.563839 / 60.7 | element 8 |
| 16 | 49.455 | 2 | air |  |
| 17 | infinity | 2.61 | 1.51633 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.1059E-04 | -1.67585E-06 | 4.93547E-08 | -4.92258E-10 |
| 10 | 0 | -5.82318E-04 | -1.82948E-05 | 5.23222E-07 | -1.10775E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 10.14 | mm | 0.0406 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 16.5 | mm | 0.066 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
