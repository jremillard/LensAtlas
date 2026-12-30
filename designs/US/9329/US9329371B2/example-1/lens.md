# Zoom lens, 10 elements, 4.4 to 17.65 mm, f/1.86 to 2.67

- lens: US9329371B2/example-1
- source: US9329371B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.4 to 17.65
- f_number: 1.86 to 2.67
- half_field_deg: 44.55 to 12.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method of
manufacturing zoom lens". It has 10 elements and 4 aspheric surfaces. The focal length is 4.4 to
17.65 mm at f/1.86 to 2.67, with a half field of 44.55 to 12.72 degrees. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 1.85748 | 44.5504 | 0.49969 | 15.82231 | 4.93279 | 3.10867 | 0.600143 |
| 2 | 6.5 | 2.05758 | 33.4752 | 2.79101 | 9.93917 | 5.6973 | 4.73594 | 0.600204 |
| 3 | 10.5 | 2.33332 | 21.1213 | 7.12071 | 5.34659 | 6.79084 | 7.15807 | 0.600245 |
| 4 | 17.65 | 2.67465 | 12.7183 | 12.63808 | 2.30028 | 9.32525 | 9.44467 | 0.600296 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.1714 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 19.9477 | 3.7 | 1.882997 / 40.76 | element 2 |
| 3 | 204.6283 | d3 | air |  |
| 4 | 79.4369 | 0.8 | 1.8061 / 40.73 | element 3 |
| 5 | 5.7047 | 4.3 | air | asphere |
| 6 | -11.4129 | 0.5 | 1.804 / 46.57 | element 4 |
| 7 | 167.343 | 0.39 | air |  |
| 8 | 31.8588 | 1.5 | 1.945944 / 17.98 | element 5 |
| 9 | -40.3748 | d9 | air |  |
| 10 | infinity | 0.3 | air | stop |
| 11 | 8.4088 | 2.6 | 1.6935 / 53.22 | element 6, asphere |
| 12 | -46.9548 | 0.2 | air | asphere |
| 13 | 9.3404 | 2.55 | 1.49782 / 82.56 | element 7 |
| 14 | -32.0335 | 0.5 | 1.90366 / 31.31 | element 8 |
| 15 | 6.3494 | 1.1 | air |  |
| 16 | 11.2931 | 1.95 | 1.49782 / 82.52 | element 9 |
| 17 | -19.0477 | d17 | air |  |
| 18 | 9.9161 | 1.8 | 1.592014 / 67.02 | element 10, asphere |
| 19 | 24.0902 | d19 | air |  |
| 20 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.6 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.6736E-04 | -2.6945E-06 | -4.1724E-09 | -6.2474E-09 |
| 11 | 0 | -1.3776E-04 | 5.029E-07 | 0 | 0 |
| 12 | 0 | 8.3651E-05 | 1.5684E-06 | 0 | 0 |
| 18 | 0 | -1.4846E-04 | 1.0242E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59998 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 44.5504 deg, position 1 | 3.65 | mm | 0.073 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 6.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.60001 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 10.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.60001 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 17.65 | mm | 0.0706 | printed | lens table of Example 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.60002 | mm | 0.00882 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
