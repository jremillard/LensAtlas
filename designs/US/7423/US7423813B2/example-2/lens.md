# Zoom lens, 7 elements, 6.77 to 32.91 mm, f/2.8 to 6.11

- lens: US7423813B2/example-2
- source: US7423813B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.77 to 32.91
- f_number: 2.8 to 6.11
- half_field_deg: 30.71 to 6.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
including the same". It has 7 elements and 5 aspheric surfaces. The focal length is 6.77 to 32.91 mm
at f/2.8 to 6.11, with a half field of 30.71 to 6.5 degrees. The table gives 3 positions.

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
| 1 | 6.77 | 2.8 | 30.71 | 1 | 14.22 | 4.38 | 2.04 |
| 2 | 14.94 | 4.05 | 14.02 | 4.21 | 5.51 | 4.45 | 5.97 |
| 3 | 32.91 | 6.11 | 6.5 | 8.28 | 0.7 | 4.5 | 12.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.307 | 2.1 | 1.497 / 81.54 | element 1 |
| 2 | 707.741 | d2 | air |  |
| 3 | -30.387 | 1 | 1.8061 / 40.92 | element 2 |
| 4 | 5.676 | 3.33 | air | asphere |
| 5 | 13.512 | 1.5 | 1.92286 / 20.88 | element 3 |
| 6 | 32.467 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 5.515 | 2.6 | 1.497 / 81.54 | element 4, asphere |
| 9 | -104.444 | 0.1 | air | asphere |
| 10 | 6.348 | 0.5 | 2.00069 / 25.46 | element 5 |
| 11 | 4.03 | 2.73 | 1.56384 / 60.67 | element 6 |
| 12 | 13.42 | d12 | air |  |
| 13 | -4.071 | 1 | 1.48749 / 70.41 | element 7, asphere |
| 14 | -19.326 | d14 | air | asphere |
| 15 | infinity | 0.86 | 1.53996 / 59.45 |  |
| 16 | infinity | 0.27 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.3065E-04 | -1.94598E-05 | 4.18498E-07 | -2.70943E-08 |
| 8 | -0.057 | -4.57613E-04 | -2.98302E-06 | -1.04928E-06 | 0 |
| 9 | -246.372 | -2.44514E-05 | 1.42024E-05 | -2.23737E-06 | 6.04441E-08 |
| 13 | -6.84 | -2.07073E-02 | 1.755E-03 | -2.53861E-04 | 2.1531E-05 |
| 14 | 7.392 | -4.71194E-03 | 4.74756E-04 | -2.94259E-05 | 1.92302E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.77 | mm | 0.0271 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14.94 | mm | 0.0598 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 32.91 | mm | 0.224 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
