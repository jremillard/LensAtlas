# Zoom lens, 12 elements, 1 to 1.2 mm, f/1.51 to 1.71

- lens: US9772477B2/example-2
- source: US9772477B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.2
- f_number: 1.51 to 1.71
- half_field_deg: 28.8 to 24.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 12 elements and 4 aspheric surfaces. The focal length is 1 to 1.2 mm at
f/1.51 to 1.71, with a half field of 28.8 to 24.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.51 | 28.8 | 0.3316 | 0.8367 | 0.0515 | 0.0221 | 0.000299 |
| 2 | 1.13 | 1.62 | 25.7 | 0.1487 | 0.6828 | 0.2428 | 0.1676 | 0.000313 |
| 3 | 1.2 | 1.71 | 24.2 | 0.0686 | 0.5884 | 0.3438 | 0.2411 | 0.000276 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3234 | 0.0783 | 1.62041 / 60.29 | element 1 |
| 2 | 0.9509 | 0.4251 | air |  |
| 3 | -8.0013 | 0.0661 | 1.59282 / 68.62 | element 2 |
| 4 | 2.0865 | 0.2193 | air |  |
| 5 | -147.9776 | 0.1959 | 1.491 / 57.58 | element 3, asphere |
| 6 | -83.8006 | d6 | air | asphere |
| 7 | 3.7956 | 0.2235 | 1.8061 / 33.27 | element 4 |
| 8 | -6.6926 | 0.0098 | air |  |
| 9 | 2.4936 | 0.4451 | 1.834 / 37.16 | element 5 |
| 10 | -1.6086 | 0.0686 | 1.80518 / 25.42 | element 6 |
| 11 | 36.6507 | d11 | air |  |
| 12 | 1.8733 | 0.1467 | 1.48749 / 70.24 | element 7 |
| 13 | -14.9314 | d13 | air |  |
| 14 | 1.4478 | 0.0637 | 1.68893 / 31.08 | element 8, asphere |
| 15 | 0.7004 | 0.3103 | air | asphere |
| 16 | -0.7713 | 0.0543 | 1.72825 / 28.46 | element 9 |
| 17 | 3.5202 | 0.329 | 1.497 / 81.61 | element 10 |
| 18 | -1.0437 | 0.0098 | air |  |
| 19 | 103.214 | 0.3004 | 1.7725 / 49.6 | element 11 |
| 20 | -1.3762 | d20 | air |  |
| 21 | 4.7994 | 0.2084 | 1.816 / 46.62 | element 12 |
| 22 | -4.168 | 0.3967 | air |  |
| 23 | infinity | 1.4109 | 1.51633 / 64.14 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 276.66105 | 2.9447957E-16 | 9.1188312E-02 | -9.4291604E-02 | -1.0705278E+00 | 6.7094318E+00 | -1.5104313E+01 | 1.0153414E+01 |
| 6 | 10130.004 | -3.5348924E-15 | 6.9008353E-02 | -6.9166663E-01 | 2.1181584E+00 | 7.5413885E-02 | -2.0689618E+01 | 6.560371E+01 |
| 14 | 0 | 0 | -1.5631807E+00 | 0 | 4.1149346E+00 | 0 | -1.2564298E+01 | 0 |
| 15 | 0 | 0 | -1.6758674E+00 | 0 | 4.4512239E+00 | 0 | -1.6062898E+01 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 5 | -8.1180801E-01 | 4.2626119E+01 | -9.5946562E+01 | 1.320265E+01 | 1.3383724E+02 | -1.298687E+02 | 3.5608836E+01 |
| 6 | -1.064398E+02 | 1.1014419E+02 | -6.9851718E+01 | -2.0521907E+01 | 1.1167891E+02 | -1.0525177E+02 | 3.3532812E+01 |
| 14 | 1.8119574E+01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 15 | 2.2510012E+01 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 1.13 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 1.2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field,
  thicknesses, distance to the image.
