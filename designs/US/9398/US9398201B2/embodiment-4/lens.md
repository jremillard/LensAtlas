# Zoom lens, 18 elements, 14.56 to 240.001 mm, f/3.64 to 6.55

- lens: US9398201B2/embodiment-4
- source: US9398201B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.56 to 240.001
- f_number: 3.64 to 6.55
- half_field_deg: 39.64 to 2.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 18 elements and 3 aspheric
surfaces. The focal length is 14.56 to 240.001 mm at f/3.64 to 6.55, with a half field of 39.64 to
2.56 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d28 | d30 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.56 | 3.64034 | 39.6355 | 0.45 | 32.0705 | 1.6 | 7.4357 | 0.45 | 20.744294 |
| 2 | 59.1136 | 5.72056 | 10.0724 | 33.128 | 8.0673 | 6.0535 | 7.5517 | 14.1292 | 20.745107 |
| 3 | 240.0006 | 6.55286 | 2.5618 | 64.5054 | 1 | 1.5864 | 14.2107 | 30.8358 | 20.740951 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.9663 | 1.8 | 1.68893 / 31.2 | element 1 |
| 2 | 56.8754 | 6.8481 | 1.497 / 81.6 | element 2 |
| 3 | -523.5719 | 0.2 | air |  |
| 4 | 64.0726 | 3.6823 | 1.497 / 81.6 | element 3 |
| 5 | 192.7406 | d5 | air |  |
| 6 | 45.1642 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 14.3603 | 6.9273 | air |  |
| 8 | -44.6447 | 0.7 | 1.83481 / 42.7 | element 5 |
| 9 | 53.9641 | 0.2 | air |  |
| 10 | 29.6167 | 3.1593 | 1.94595 / 18 | element 6 |
| 11 | -140.8978 | 2.8335 | air |  |
| 12 | -20.5943 | 0.7 | 1.8042 / 46.5 | element 7 |
| 13 | -58.344 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 16.6169 | 1.4024 | 1.92286 / 20.9 | element 8 |
| 16 | 22.0545 | 1.006 | air |  |
| 17 | 84.8402 | 0.8 | 1.772 / 50 | element 9 |
| 18 | 52.8134 | 0.2 | air | asphere |
| 19 | 18.3057 | 3.6506 | 1.48749 / 70.4 | element 10 |
| 20 | -35.7784 | 0.2 | air |  |
| 21 | 61.4194 | 0.6 | 1.76182 / 26.6 | element 11 |
| 22 | 11.3498 | 2.305 | 1.48749 / 70.4 | element 12 |
| 23 | 21.659 | 1.413 | air |  |
| 24 | 28.6895 | 3.9798 | 1.525 / 70.3 | element 13, asphere |
| 25 | -16.361 | 0.6 | 1.54814 / 45.8 | element 14 |
| 26 | -50.9029 | 1.4314 | air |  |
| 27 | 71.4813 | 2.2166 | 1.51742 / 52.1 | element 15 |
| 28 | -27.2019 | d28 | air |  |
| 29 | 81.9476 | 0.7 | 1.525 / 70.3 | element 16 |
| 30 | 14.3074 | d30 | air | asphere |
| 31 | -14.0921 | 0.7 | 1.59282 / 68.6 | element 17 |
| 32 | -20.5458 | d32 | air |  |
| 33 | -35.1071 | 1.3627 | 1.92286 / 20.9 | element 18 |
| 34 | -26.3052 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 5.1278E-05 | 9.0744E-08 | -4.56669E-10 | 5.08991E-12 |
| 24 | 0 | -1.64653E-05 | 0 | 0 | 0 |
| 30 | 0 | -1.95053E-05 | -7.39585E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.56 | mm | 0.0582 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.744 | mm | 0.083 | printed | lens table of Embodiment 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.6355 deg, position 1 | 10.815 | mm | 0.216 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 59.1136 | mm | 0.236 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.744 | mm | 0.083 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 240.0006 | mm | 0.96 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 20.744 | mm | 0.12 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
