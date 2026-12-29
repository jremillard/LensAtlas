# Zoom lens, 13 elements, 24.7 to 116.995 mm, f/3.53 to 5.69

- lens: US5585970A/embodiment-9
- source: US5585970A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 116.995
- f_number: 3.53 to 5.69
- half_field_deg: 42.95 to 10.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with high zoom ratio". It has 13
elements and 2 aspheric surfaces. The focal length is 24.7 to 116.995 mm at f/3.53 to 5.69, with a
half field of 42.95 to 10.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 24.6997 | 3.53 | 42.95 | 47.8052 | 1 | 20.9948 | 38.09689 |
| 2 | 48.9995 | not given | not given | 16.5638 | 9.0924 | 11.0192 | 56.57708 |
| 3 | 116.9947 | 5.69 | 10.3 | 1 | 27.4128 | 1 | 95.473171 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -102.5666 | 2 | 1.744 / 45.01 | element 1 |
| 2 | 27.7615 | 2.7 | air | asphere |
| 3 | 47.1181 | 9.2 | 1.80518 / 25.46 | element 2 |
| 4 | -127.4792 | 2 | 1.62041 / 60.35 | element 3 |
| 5 | 41.116 | d5 | air |  |
| 6 | 43.01 | 1.3 | 1.80518 / 25.46 | element 4 |
| 7 | 27.5706 | 6 | 1.48749 / 70.24 | element 5 |
| 8 | -125.6222 | 0.1 | air |  |
| 9 | 48.604 | 7 | 1.48749 / 70.24 | element 6 |
| 10 | -34.6797 | 1.3 | 1.8306 / 36.54 | element 7 |
| 11 | -104.3509 | 0.1 | air |  |
| 12 | 41.6905 | 5 | 1.62041 / 60.35 | element 8 |
| 13 | -378.6553 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | -310.6938 | 3.5 | 1.7552 / 27.64 | element 9 |
| 16 | -25.7149 | 1.1 | 1.51454 / 54.62 | element 10 |
| 17 | 43.2109 | 1.8 | air |  |
| 18 | -44.413 | 1.1 | 1.744 / 45.06 | element 11 |
| 19 | 222.768 | d19 | air |  |
| 20 | 76.1804 | 7 | 1.48749 / 70.45 | element 12, asphere |
| 21 | -22.9066 | 1 | air |  |
| 22 | -20.1997 | 1.5 | 1.80518 / 25.36 | element 13 |
| 23 | -28.6184 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.073E-05 | -6.607E-09 | 8.487E-12 | -1.739E-14 |
| 20 | 0 | -9.966E-06 | -2.058E-08 | 1.242E-10 | -2.184E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.6997 | mm | 0.0988 | printed | lens table of Embodiment 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.0994 | mm | 0.152 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 48.9995 | mm | 0.196 | printed | lens table of Embodiment 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.5808 | mm | 0.226 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 116.9947 | mm | 0.468 | printed | lens table of Embodiment 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 95.4826 | mm | 0.382 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
