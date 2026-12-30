# Zoom lens, 8 elements, 3.991 to 18.189 mm, f/2.8 to 4.8

- lens: US7336428B2/example-1
- source: US7336428B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.991 to 18.189
- f_number: 2.8 to 4.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 5 aspheric surfaces. The focal length is 3.991 to
18.189 mm at f/2.8 to 4.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 3.991 | 2.8 | not given | 26.79 | 5.33 | 2.41 |
| 2 | 8.545 | 3.67 | not given | 9.98 | 12.9 | 2.2 |
| 3 | 18.189 | 4.8 | not given | 2.08 | 28.33 | 1.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.49 | 1.31 | 1.7725 / 49.6 | element 1 |
| 2 | 8.803 | 2.41 | air |  |
| 3 | 18.045 | 1.43 | 1.7433 / 49.33 | element 2, asphere |
| 4 | 8.094 | 3.05 | air | asphere |
| 5 | 14.99 | 2.92 | 1.84666 / 23.78 | element 3 |
| 6 | 40.52 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 14.36 | 1.96 | 1.7433 / 49.33 | element 4, asphere |
| 9 | -331.278 | 0.37 | air |  |
| 10 | 12.927 | 3.5 | 1.7725 / 49.6 | element 5 |
| 11 | 115.263 | 2.37 | 1.84666 / 23.78 | element 6 |
| 12 | 7.486 | 0.69 | air |  |
| 13 | 33.417 | 1.95 | 1.48749 / 70.23 | element 7 |
| 14 | -13.786 | d14 | air |  |
| 15 | 21.995 | 2.97 | 1.497 / 81.54 | element 8, asphere |
| 16 | -21.106 | d16 | air | asphere |
| 17 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.44 | air |  |
| 19 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2.076 | 6.45927E-05 | 6.49359E-06 | -8.75295E-08 | 3.45632E-10 |
| 4 | -0.123 | -2.45406E-04 | 6.68743E-06 | -1.43236E-07 | -2.58394E-10 |
| 8 | -2.842 | 5.45802E-05 | -8.40498E-07 | 3.93728E-08 | -8.90443E-10 |
| 15 | 17.207 | -4.08931E-04 | 3.36877E-05 | -1.34835E-06 | 1.83688E-08 |
| 16 | -5.667 | -2.68421E-04 | 8.59656E-05 | -4.00016E-06 | 9.20195E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.991 | mm | 0.016 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 8.545 | mm | 0.0342 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 18.189 | mm | 0.0728 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
