# Zoom lens, 11 elements, 39.5 to 172.968 mm, f/4.6 to 12.63

- lens: US6061187A/embodiment-1
- source: US6061187A
- example: TABLES 1 and 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.5 to 172.968
- f_number: 4.6 to 12.63
- half_field_deg: 28.44 to 7.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Zoom lens system with a high zoom
ratio". It has 11 elements and 2 aspheric surfaces. The focal length is 39.5 to 172.968 mm at f/4.6
to 12.63, with a half field of 28.44 to 7.1 degrees. The table gives 2 positions.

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
| 1 | 39.5 | 4.6 | 28.44 | 2.85 | 15.2224 | 8.221 |
| 2 | 172.968 | 12.63 | 7.1 | 14.6832 | 2.61 | 90.979 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.623 | 1 | 1.834 / 37.34 | element 1 |
| 2 | -2795.089 | 0.1 | air |  |
| 3 | 89.124 | 4 | 1.51823 / 58.96 | element 2 |
| 4 | -27.409 | 0.1 | air |  |
| 5 | 28.959 | 3.11 | 1.48749 / 70.44 | element 3 |
| 6 | -1460.752 | d6 | air |  |
| 7 | -22.762 | 2.5 | 1.835 / 42.98 | element 4 |
| 8 | 13.704 | 3.5 | 1.72825 / 28.32 | element 5 |
| 9 | -36.18 | 1.21 | air |  |
| 10 | infinity | 1.14 | air | stop |
| 11 | 83.181 | 6.6 | 1.5168 / 64.2 | element 6 |
| 12 | -12.556 | 0.95 | 1.84666 / 23.78 | element 7 |
| 13 | -26.233 | 0.1 | air |  |
| 14 | -316.242 | 2.98 | 1.58913 / 61.25 | element 8 |
| 15 | -19.836 | 1.2 | air | asphere |
| 16 | infinity | d16 | air |  |
| 17 | -36.587 | 3.47 | 1.81474 / 37.03 | element 9, asphere |
| 18 | -12.665 | 1 | 1.48749 / 70.44 | element 10 |
| 19 | 56.027 | 4.55 | air |  |
| 20 | -13.575 | 1.2 | 1.8042 / 46.5 | element 11 |
| 21 | -49.06 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -6.22786492 | -8.906054653676E-05 | 3.827149165004E-07 | -1.618405591476E-09 |
| 17 | -28.72078151 | -7.320275643305E-05 | 4.13601870749E-07 | -2.053958451616E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.5 | mm | 0.158 | printed | TABLES 1 and 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.221 | mm | 0.237 | printed | TABLES 1 and 2 in text.md |
| f_2 | focal length | position 2 | 172.968 | mm | 0.692 | printed | TABLES 1 and 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 90.979 | mm | 1.037808 | printed | TABLES 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names no surface as the stop. Surface 10 is a flat surface in air in the second lens
  group and is used as the stop; surface 16 is a second one behind the group.
- Only the two end positions of the zoom are printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
