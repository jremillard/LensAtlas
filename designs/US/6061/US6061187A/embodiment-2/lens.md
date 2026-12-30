# Zoom lens, 11 elements, 39.494 to 172.699 mm, f/4.6 to 12.61

- lens: US6061187A/embodiment-2
- source: US6061187A
- example: TABLES 3 and 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.494 to 172.699
- f_number: 4.6 to 12.61
- half_field_deg: 28.44 to 7.09
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Zoom lens system with a high zoom
ratio". It has 11 elements and 2 aspheric surfaces. The focal length is 39.494 to 172.699 mm at
f/4.6 to 12.61, with a half field of 28.44 to 7.09 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d21 |
|---|---|---|---|---|---|---|
| 1 | 39.494 | 4.6 | 28.44 | 2.85 | 15.0807 | 7.99 |
| 2 | 172.699 | 12.61 | 7.09 | 14.6991 | 2.6175 | 90.406 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.54 | 1 | 1.835 / 42.98 | element 1 |
| 2 | 575.357 | 0.1 | air |  |
| 3 | 69.675 | 4 | 1.48749 / 70.44 | element 2 |
| 4 | -29.058 | 0.1 | air |  |
| 5 | 27.11 | 4.03 | 1.497 / 81.61 | element 3 |
| 6 | 489.293 | d6 | air |  |
| 7 | -21.337 | 1.62 | 1.835 / 42.98 | element 4 |
| 8 | 12.86 | 3.5 | 1.72825 / 28.32 | element 5 |
| 9 | -37.709 | 1.21 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 51.687 | 6.6 | 1.497 / 81.61 | element 6 |
| 12 | -13.79 | 1.04 | 1.84666 / 23.78 | element 7 |
| 13 | -27.089 | 0.1 | air |  |
| 14 | -324.076 | 2.28 | 1.58913 / 61.25 | element 8 |
| 15 | -19.458 | 1.2 | air | asphere |
| 16 | infinity | d16 | air |  |
| 17 | -40.438 | 3.17 | 1.81474 / 37.03 | element 9, asphere |
| 18 | -14.233 | 1 | 1.497 / 81.61 | element 10 |
| 19 | 53.721 | 4.7 | air |  |
| 20 | -13.274 | 1.2 | 1.8042 / 46.5 | element 11 |
| 21 | -41.077 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -5.22698642 | -7.17163390182E-05 | 2.139840061343E-07 | -5.317682219928E-10 |
| 17 | -36.42734403 | -5.931983186656E-05 | 4.447741348046E-07 | -2.032630439287E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.494 | mm | 0.158 | printed | TABLES 3 and 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.99 | mm | 0.236964 | printed | TABLES 3 and 4 in text.md |
| f_2 | focal length | position 2 | 172.699 | mm | 0.691 | printed | TABLES 3 and 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 90.406 | mm | 1.036194 | printed | TABLES 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names no surface as the stop. Surface 10 is a flat surface in air in the second lens
  group and is used as the stop; surface 16 is a second one behind the group.
- Only the two end positions of the zoom are printed.
- The index of surface 8 is printed as 1.49700 with the Abbe number 28.32. Used here: 1.72825, the
  glass with 28.32 of the first embodiment. Both printed focal lengths and back focal lengths then
  follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
