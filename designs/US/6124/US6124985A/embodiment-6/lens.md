# Zoom eyepiece, 8 elements, 65.52 to 25.7 mm, f/4.7 to 1.8

- lens: US6124985A/embodiment-6
- source: US6124985A
- example: Embodiment 6, in text.md
- type: eyepiece
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 65.52 to 25.7
- f_number: 4.7 to 1.8
- half_field_deg: 12.5 to 12.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom magnifier". It has 8
elements and 2 aspheric surfaces. The focal length is 65.52 to 25.7 mm at f/4.7 to 1.8, with a half
field of 12.5 to 12.6 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d15 |
|---|---|---|---|---|---|---|
| 1 | 65.52 | 4.7 | 12.5 | 19.29 | 3.35 | 41.350346 |
| 2 | 25.7 | 1.8 | 12.6 | 10.96 | 11.68 | 38.681221 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.897 | 3 | 1.7725 / 49.6 | element 1 |
| 2 | -329.08 | d2 | air |  |
| 3 | -16.5 | 1.5 | 1.744 / 44.8 | element 2 |
| 4 | 21.086 | 2.33 | air |  |
| 5 | -16.841 | 1.5 | 1.49176 / 57.4 | element 3, asphere |
| 6 | -1631 | d6 | air |  |
| 7 | -127.481 | 3.5 | 1.49176 / 57.4 | element 4 |
| 8 | -37.552 | 0.2 | air | asphere |
| 9 | -3228 | 7.5 | 1.60311 / 60.7 | element 5 |
| 10 | -40 | 0.2 | air |  |
| 11 | 619.8 | 3.5 | 1.80518 / 25.4 | element 6 |
| 12 | 45 | 15 | 1.6516 / 58.5 | element 7 |
| 13 | -45 | 0.2 | air |  |
| 14 | 55.488 | 11 | 1.6516 / 58.5 | element 8 |
| 15 | -157.325 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | 9.89E-05 | 1.667E-06 |
| 8 | 0 | 1.564E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 65.52 | mm | 0.262 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.35 | mm | 0.165 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 25.7 | mm | 0.103 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.68 | mm | 0.155 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is a zoom magnifier. The table runs from the eye to the object, so the eye stands in front of
  surface 1 and the object lies at the image plane of the table.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
