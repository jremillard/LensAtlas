# Zoom lens, 6 elements, 8.16 to 23.51 mm, f/2.88 to 5.56

- lens: US7656590B2/example-11
- source: US7656590B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 8.16 to 23.51
- f_number: 2.88 to 5.56
- half_field_deg: 32.19 to 11.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus". It has 6
elements and 7 aspheric surfaces. The focal length is 8.16 to 23.51 mm at f/2.88 to 5.56, with a
half field of 32.19 to 11.03 degrees. The table gives 5 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 8.16 | 2.88 | 32.19 | 13.27 | 1.59 | 2.36 | 4.15 |
| 2 | 10.5 | 3.31 | 24.41 | 9.74 | 4.53 | 1.96 | 3.61 |
| 3 | 13.39 | 3.78 | 18.995 | 6.63 | 7.88 | 1.04 | 3.37 |
| 4 | 18.08 | 4.63 | 14.14 | 4.15 | 8.34 | 4.72 | 3.01 |
| 5 | 23.51 | 5.56 | 11.03 | 2.27 | 10.06 | 7.2 | 2.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.671 | 0.7 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 14.047 | 0.7 | 1.63387 / 23.38 | element 2, asphere |
| 3 | 35.585 | d3 | air | asphere |
| 4 | infinity | 0 | air | stop |
| 5 | 5.496 | 1.57 | 1.7432 / 49.34 | element 3, asphere |
| 6 | -35.657 | 0.15 | air | asphere |
| 7 | 8.705 | 1.82 | 1.92286 / 18.9 | element 4 |
| 8 | 3.746 | d8 | air |  |
| 9 | 80 | 0.8 | 1.52542 / 55.78 | element 5 |
| 10 | 29.136 | d10 | air | asphere |
| 11 | -419.759 | 2.2 | 1.7432 / 49.34 | element 6 |
| 12 | -10.902 | d12 | air | asphere |
| 13 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.122 | -3.61952E-05 | 1.00973E-05 | -2.32003E-07 | 2.09996E-09 |
| 2 | 0.97 | -2.4691E-04 | 1.48213E-05 | -2.65313E-07 | 0 |
| 3 | 0 | -8.54922E-05 | 1.65424E-05 | -3.97467E-07 | 4.80196E-09 |
| 5 | -1.838 | 8.72041E-04 | 1.55077E-05 | -5.16964E-06 | 5.97515E-07 |
| 6 | 0 | 4.66902E-04 | 5.33655E-06 | -4.2997E-06 | 6.58448E-07 |
| 10 | 0 | 1.83567E-04 | -1.58925E-05 | 5.62901E-07 | -1.12511E-08 |
| 12 | -6.584 | -5.37999E-04 | 1.01657E-05 | -1.17559E-07 | 5.95227E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.16 | mm | 0.0326 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 10.5 | mm | 0.042 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 13.39 | mm | 0.0536 | printed | lens table of Example 11 in text.md |
| f_4 | focal length | position 4 | 18.08 | mm | 0.0723 | printed | lens table of Example 11 in text.md |
| f_5 | focal length | position 5 | 23.51 | mm | 0.094 | printed | lens table of Example 11 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.81 | mm | 0.0232 | printed | lens table of Example 11 in text.md |
| ih_1 | image height of the chief ray, magnitude | 32.19 deg, position 1 | 4.55 | mm | 0.091 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
