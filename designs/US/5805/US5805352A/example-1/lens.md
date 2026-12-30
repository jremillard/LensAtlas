# Zoom lens, 3 elements, 39.14 to 58.2 mm, f/5.4 to 8

- lens: US5805352A/example-1
- source: US5805352A
- example: Example 1 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 58.2
- f_number: 5.4 to 8
- half_field_deg: 28.95 to 20.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system having two lens units".
It has 3 elements and 2 aspheric surfaces. The focal length is 39.14 to 58.2 mm at f/5.4 to 8, with
a half field of 28.95 to 20.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses P for 1 + K; its P is reduced by 1 here.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 39.14 | 5.4 | 28.95 | 28.057 | 5.76 |
| 2 | 47.73 | 6.6 | 24.4 | 22.585 | 15.15 |
| 3 | 58.2 | 8 | 20.4 | 18.099 | 26.99 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -160.4978 | 7.3605 | 1.5927 / 35.29 | element 1, asphere |
| 2 | 27.3798 | 10.7676 | 1.55232 / 63.75 | element 2 |
| 3 | -16.3842 | 1 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | -19.1142 | 1.5 | 1.51633 / 64.15 | element 3, asphere |
| 6 | 750.8655 | d6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 4.4896 | -6.0904E-05 | -2.1606E-07 | 5.0236E-09 | -8.1504E-11 |
| 5 | -0.8372 | -1.825E-05 | -8.2795E-08 | 1.0415E-09 | -1.0295E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 5.76 | mm | 0.5 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 47.73 | mm | 0.191 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 15.15 | mm | 0.5 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 58.2 | mm | 0.233 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 26.99 | mm | 0.5 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces d stand one line apart from the radii in the text of the patent; they are numbered with
  the radii here.
- The patent prints 26.99 mm as the image distance at 58.20 mm; the table gives 26.59 and all other
  values follow, so this looks like a misprint of one digit.
- The printed minus signs of an index or an Abbe number are scanning faults.
- The table was read by an AI from the text of the patent and traced before it was taken.
