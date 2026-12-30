# Zoom lens, 11 elements, 39.506 to 173.006 mm, f/4.6 to 12.63

- lens: US6061187A/embodiment-4
- source: US6061187A
- example: TABLES 7 and 8 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.506 to 173.006
- f_number: 4.6 to 12.63
- half_field_deg: 28.44 to 7.09
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Zoom lens system with a high zoom
ratio". It has 11 elements and 2 aspheric surfaces. The focal length is 39.506 to 173.006 mm at
f/4.6 to 12.63, with a half field of 28.44 to 7.09 degrees. The table gives 2 positions.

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
| 1 | 39.506 | 4.6 | 28.44 | 2.85 | 14.9473 | 7.708 |
| 2 | 173.006 | 12.63 | 7.09 | 14.97824 | 2.6402 | 91.007 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.37 | 1 | 1.835 / 42.98 | element 1 |
| 2 | 428.811 | 0.1 | air |  |
| 3 | 69.941 | 4 | 1.48749 / 70.44 | element 2 |
| 4 | -29.131 | 0.1 | air |  |
| 5 | 28.916 | 3.56 | 1.497 / 81.61 | element 3 |
| 6 | -1379.189 | d6 | air |  |
| 7 | -23.013 | 1.82 | 1.835 / 42.98 | element 4 |
| 8 | 12.671 | 3.5 | 1.7552 / 27.53 | element 5 |
| 9 | -42.632 | 1.21 | air |  |
| 10 | infinity | 0 | air | stop |
| 11 | 56.635 | 6.56 | 1.5168 / 64.2 | element 6 |
| 12 | -12.839 | 1.16 | 1.84666 / 23.78 | element 7 |
| 13 | -33.525 | 0.45 | air |  |
| 14 | -714.912 | 3 | 1.62299 / 58.12 | element 8 |
| 15 | -18.07 | 1.2 | air | asphere |
| 16 | infinity | d16 | air |  |
| 17 | -36.695 | 3.12 | 1.81474 / 37.03 | element 9, asphere |
| 18 | -13.992 | 1 | 1.497 / 81.61 | element 10 |
| 19 | 49.871 | 5.07 | air |  |
| 20 | -12.507 | 1.2 | 1.8042 / 46.5 | element 11 |
| 21 | -31.129 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -4.34261506 | -7.273661305199E-05 | 2.361026984804E-07 | -8.086363613068E-10 |
| 17 | -27.81007021 | -5.846720309966E-05 | 4.539841373181E-07 | -1.965565496041E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.506 | mm | 0.158 | printed | TABLES 7 and 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.708 | mm | 0.237036 | printed | TABLES 7 and 8 in text.md |
| f_2 | focal length | position 2 | 173.006 | mm | 0.692 | printed | TABLES 7 and 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 91.007 | mm | 1.038036 | printed | TABLES 7 and 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names no surface as the stop. Surface 10 is a flat surface in air in the second lens
  group and is used as the stop; surface 16 is a second one behind the group.
- Only the two end positions of the zoom are printed.
- The largest A is printed as 14.79824. Used here: 14.97824 (two digits swapped): the longest focal
  length and back focal length then follow.
- A4 of surface 15 is printed without a minus sign. Used here: -0.7273661305199E-4, as in the other
  three embodiments. Without it the light does not come together.
- The table was read by an AI from the text of the patent and traced before it was taken.
