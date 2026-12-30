# Camera lens, 14 elements, 34 mm, f/1.44

- lens: US12838425B2/example-5
- source: US12838425B2
- example: Example 5, in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 34
- f_number: 1.44
- half_field_deg: 30.34
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 14 elements and 2 aspheric surfaces. The focal length is 34 mm at f/1.44, with a half field
of 30.34 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d9 | d11 | d12 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 34 | 1.44 | 30.34 | infinity | 2.25 | 11.29 | 8.92 | 2 |
| 2 | not given | not given | not given | 149.71 | 6.43 | 7.11 | 4.67 | 6.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.543 | 1.3 | 1.48749 / 70.2 | element 1 |
| 2 | 28.922 | 10.96 | air |  |
| 3 | -36.379 | 1.22 | 1.51742 / 52.4 | element 2 |
| 4 | 50.223 | 3.55 | air |  |
| 5 | 61.042 | 13.56 | 1.76385 / 48.5 | element 3 |
| 6 | -27.661 | 1.3 | 1.85478 / 24.8 | element 4 |
| 7 | -54.624 | 0.19 | air |  |
| 8 | 52.026 | 5.07 | 2.00069 / 25.5 | element 5 |
| 9 | -946.627 | d9 | air |  |
| 10 | 95.124 | 1.5 | 1.77047 / 29.7 | element 6 |
| 11 | 47.562 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -28.511 | 5.23 | 1.497 / 81.5 | element 7 |
| 14 | -17.984 | 1 | 1.77047 / 29.7 | element 8 |
| 15 | -246.706 | 2.42 | air |  |
| 16 | 66.332 | 7.83 | 1.497 / 81.5 | element 9 |
| 17 | -31.411 | 0.19 | air |  |
| 18 | 171.715 | 5.5 | 1.854 / 40.4 | element 10, asphere |
| 19 | -50.789 | d19 | air | asphere |
| 20 | 93.764 | 9.02 | 1.788 / 47.4 | element 11 |
| 21 | -29.378 | 1.25 | 1.77047 / 29.7 | element 12 |
| 22 | 36.043 | 8.36 | air |  |
| 23 | -33.721 | 1.19 | 1.6134 / 44.3 | element 13 |
| 24 | 60.722 | 9.69 | 2.00069 / 25.5 | element 14 |
| 25 | -47.682 | 13.5 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 18 | 0 | -4.97076E-06 | 3.30627E-09 | 2.12404E-11 | -4.09579E-15 | 8.64092E-17 |
| 19 | 0 | 3.12399E-06 | 4.44051E-09 | 1.9681E-11 | 3.1913E-15 | 1.15698E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34 | mm | 0.5 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints -280 for the near object. Counted from surface 1 the image would be 2.9 mm off;
  counted from the image plane, 130.29 mm behind surface 1, it falls on the printed plane. So the
  object is 149.71 mm in front of surface 1.
