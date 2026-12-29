# Zoom lens, 7 elements, 25.8 to 97 mm, f/4.6 to 9.5

- lens: US6014265A/embodiment-10
- source: US6014265A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.8 to 97
- f_number: 4.6 to 9.5
- half_field_deg: 33.41 to 10.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 7 elements
and 2 aspheric surfaces. The focal length is 25.8 to 97 mm at f/4.6 to 9.5, with a half field of
33.41 to 10.27 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d7 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 25.8 | 4.6 | 33.41 | 0.50481 | 1.47742 | 9.6682 | 5.24358 |
| 2 | 50 | 6.6 | 19.5 | 6.54922 | 6.36732 | 4.70712 | 20.03919 |
| 3 | 97 | 9.5 | 10.27 | 13.59051 | 10.52597 | 1.41972 | 46.3799 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.9886 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | -79.3757 | 0.2764 | air |  |
| 3 | 95.4591 | 2.506 | 1.48749 / 70.23 | element 2 |
| 4 | -33.7409 | d4 | air |  |
| 5 | 13.1491 | 1.992 | 1.71736 / 29.51 | element 3 |
| 6 | 20.7672 | 4.807 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -10.6979 | 1.2731 | 1.80518 / 25.42 | element 4 |
| 9 | -17.4594 | 0.3457 | air |  |
| 10 | 32.4289 | 1.9994 | 1.53172 / 48.84 | element 5 |
| 11 | -59.7777 | 0.7706 | air |  |
| 12 | 121.1517 | 3.0524 | 1.51633 / 64.14 | element 6 |
| 13 | -13.2184 | d13 | air | asphere |
| 14 | -9.7829 | 1.5 | 1.6968 / 55.53 | element 7, asphere |
| 15 | 282.8806 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.1264 | 8.821E-08 | 4.3852E-09 | 2.0624E-10 |
| 14 | -1.2746 | 3.9147E-07 | -1.7833E-08 | 6.3622E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.8 | mm | 0.103 | printed | lens table of Embodiment 10 in text.md |
| ih_1 | image height of the chief ray, magnitude | 33.41 deg, position 1 | 17.3 | mm | 0.346 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 16.1377). The
  patent means something else, or the number was misread.
