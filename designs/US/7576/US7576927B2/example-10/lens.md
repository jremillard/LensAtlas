# Zoom lens, 7 elements, 6.6 to 31 mm, f/3.91 to 6.32

- lens: US7576927B2/example-10
- source: US7576927B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.6 to 31
- f_number: 3.91 to 6.32
- half_field_deg: 31.49 to 6.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and electronic imaging apparatus
incorporating the same". It has 7 elements and 6 aspheric surfaces. The focal length is 6.6 to 31 mm
at f/3.91 to 6.32, with a half field of 31.49 to 6.99 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.6 | 3.91 | 31.49 | 1 | 15.03 | 2.67 | 4.81 |
| 2 | 14.15 | 4.51 | 14.745 | 6.14 | 7.51 | 8.2 | 5.62 |
| 3 | 31 | 6.32 | 6.99 | 12.38 | 1.08 | 13.53 | 7.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.642 | 2.9 | 1.43875 / 94.93 | element 1, asphere |
| 2 | -33.135 | d2 | air | asphere |
| 3 | -17.55 | 0.8 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 6.509 | 1.4 | air | asphere |
| 5 | 11.036 | 1.65 | 1.92286 / 20.88 | element 3 |
| 6 | 30.137 | d6 | air |  |
| 7 | infinity | 0.19 | air | stop |
| 8 | 5.939 | 1.82 | 1.64005 / 39.8 | element 4, asphere |
| 9 | -30.831 | 0.12 | air | asphere |
| 10 | 7.767 | 1.9 | 1.72916 / 52.85 | element 5 |
| 11 | -39.677 | 0.7 | 1.84666 / 23.78 | element 6 |
| 12 | 3.807 | d12 | air |  |
| 13 | 24.465 | 2.5 | 1.70154 / 41.24 | element 7 |
| 14 | -19.399 | d14 | air |  |
| 15 | infinity | 0.81 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.57 | air |  |
| 17 | infinity | 0.47 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.75938E-05 | 1.20753E-06 | -1.46223E-08 | 2.14106E-10 |
| 2 | 0 | -1.88727E-05 | 2.57005E-06 | -5.84582E-08 | 7.23429E-10 |
| 3 | 0 | 2.51042E-04 | -2.30552E-06 | -1.30718E-08 | 9.50618E-10 |
| 4 | 0 | -2.87328E-04 | 7.95321E-06 | -7.04413E-07 | 1.02918E-08 |
| 8 | 0 | -2.85331E-04 | -1.78138E-05 | 5.74287E-06 | -6.48494E-07 |
| 9 | 0 | 4.01044E-04 | -6.65678E-07 | 1.94321E-08 | -4.40726E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.6 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 14.15 | mm | 0.0566 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 31 | mm | 0.124 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
