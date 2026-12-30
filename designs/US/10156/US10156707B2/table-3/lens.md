# Zoom lens, 8 elements, 4.63 to 34.92 mm, f/3.81 to 6.84

- lens: US10156707B2/table-3
- source: US10156707B2
- example: Table 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.63 to 34.92
- f_number: 3.81 to 6.84
- half_field_deg: 42.09 to 6.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 8 elements and 7 aspheric surfaces. The focal length is 4.63 to
34.92 mm at f/3.81 to 6.84, with a half field of 42.09 to 6.68 degrees. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 3.81236 | 42.0932 | 0.4 | 10.19987 | 4.7875 | 2.59965 | 0.600298 |
| 2 | 9.1 | 5.26535 | 25.4927 | 1.58487 | 5.13906 | 9.2948 | 2.84966 | 0.600558 |
| 3 | 17.7 | 6.06678 | 13.0185 | 7.5502 | 2.83506 | 11.17093 | 3.95153 | 0.600727 |
| 4 | 34.92 | 6.83942 | 6.68168 | 12.12811 | 0.5704 | 14.0375 | 3.49965 | 0.600829 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.3926 | 0.4 | 1.84666 / 23.8 | element 1 |
| 2 | 11.1253 | 2.4 | 1.62263 / 58.19 | element 2 |
| 3 | -188.5599 | d3 | air | asphere |
| 4 | -110.8316 | 0.3 | 1.83481 / 42.73 | element 3 |
| 5 | 4.9051 | 1.9 | air |  |
| 6 | -33.6723 | 0.7 | 1.53113 / 55.9 | element 4, asphere |
| 7 | 8.9314 | 0.1 | air | asphere |
| 8 | 7.8592 | 1 | 1.94595 / 17.98 | element 5 |
| 9 | 18 | d9 | air |  |
| 10 | infinity | 0.2 | air | stop |
| 11 | 3.9086 | 2 | 1.58913 / 61.24 | element 6, asphere |
| 12 | -8.4504 | 0.2 | air | asphere |
| 13 | 46.8242 | 1.1 | 1.63551 / 23.89 | element 7 |
| 14 | 4.4257 | d14 | air | asphere |
| 15 | 28.5749 | 1.3 | 1.53113 / 55.9 | element 8, asphere |
| 16 | -34.5274 | d16 | air |  |
| 17 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 18 | infinity | 0.39 | air |  |
| 19 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.31891E-05 | 3.67047E-08 | 0 | 0 |
| 6 | 0 | -2.626E-03 | 5.99532E-05 | 8.21675E-06 | -3.25393E-07 |
| 7 | 0 | -2.78015E-03 | 1.73673E-04 | -7.25525E-07 | 0 |
| 11 | 0 | -1.09066E-03 | 0 | 0 | 0 |
| 12 | 0 | 2.18089E-03 | 0 | 0 | 0 |
| 14 | 0.1731 | 1.93942E-03 | 3.89327E-04 | 2.11441E-05 | 0 |
| 15 | 0 | 1.59177E-04 | 6.48193E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | lens table of Table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59999 | mm | 0.006 | printed | lens table of Table 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.0932 deg, position 1 | 3.3 | mm | 0.066 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 9.1 | mm | 0.051 | printed | lens table of Table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59999 | mm | 0.006 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 17.7 | mm | 0.0708 | printed | lens table of Table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59997 | mm | 0.00885 | printed | lens table of Table 3 in text.md |
| f_4 | focal length | position 4 | 34.92 | mm | 0.14 | printed | lens table of Table 3 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.59994 | mm | 0.0175 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the F-numbers and half fields of positions 2 to 4 in the reverse order: 6.83942,
  6.06678 and 5.26535, and 6.68168, 13.01848 and 25.49271 degrees. The printed image height of 4.05
  mm fits only the order used here, which is also that of the other examples.
