# Zoom lens, 16 elements, 24.72 to 116.5 mm, f/3.6 to 5.63

- lens: US7209299B2/example-1
- source: US7209299B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 116.5
- f_number: 3.6 to 5.63
- half_field_deg: 41.79 to 10.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Vibration reduction zoom lens system". It has 16
elements and one aspheric surface. The focal length is 24.72 to 116.5 mm at f/3.6 to 5.63, with a
half field of 41.79 to 10.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d19 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 3.601 | 41.79 | 2.1726 | 19.3969 | 2.5585 | 17.0465 | 38.079004 |
| 2 | 70 | not given | not given | 22.1435 | 6.5646 | 15.4829 | 4.1222 | 51.003147 |
| 3 | 116.5 | 5.627 | 10.145 | 34.7219 | 2.6583 | 18.5624 | 1.0426 | 54.082006 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 242.1205 | 1.9 | 1.84666 / 23.78 | element 1 |
| 2 | 64.7339 | 7.3 | 1.755 / 52.32 | element 2 |
| 3 | -1831.6851 | 0.1 | air |  |
| 4 | 47.9741 | 4.8 | 1.816 / 46.63 | element 3 |
| 5 | 104.4072 | d5 | air |  |
| 6 | 78.9037 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 78.9037 | 1.15 | 1.83481 / 42.72 | element 5 |
| 8 | 13.0924 | 6.6 | air |  |
| 9 | -48.8888 | 0.9 | 1.83481 / 42.72 | element 6 |
| 10 | 38.2686 | 0.1 | air |  |
| 11 | 25.4358 | 5.3 | 1.805182 / 25.41 | element 7 |
| 12 | -27.7531 | 0.16 | air |  |
| 13 | -25.7724 | 0.9 | 1.83481 / 42.72 | element 8 |
| 14 | -9999 | d14 | air |  |
| 15 | 32.4485 | 0.8 | 1.805182 / 25.41 | element 9 |
| 16 | 18.3178 | 4.6 | 1.497 / 81.61 | element 10 |
| 17 | -31.0784 | 2 | air |  |
| 18 | 27.6876 | 2.2 | 1.48749 / 70.24 | element 11 |
| 19 | 229.3722 | d19 | air |  |
| 20 | -68.9111 | 2.5 | 1.84666 / 23.78 | element 12 |
| 21 | -20.4254 | 0.1 | air |  |
| 22 | -19.5549 | 0.8 | 1.83481 / 42.72 | element 13 |
| 23 | 98.5615 | d23 | air |  |
| 24 | 232.6091 | 6.2 | 1.497 / 81.61 | element 14 |
| 25 | -24.6231 | 0.1 | air |  |
| 26 | 60.7408 | 4.8 | 1.48749 / 70.24 | element 15 |
| 27 | -56.4358 | 4.5552 | air |  |
| 28 | -23.4921 | 1.1 | 1.84666 / 23.78 | element 16 |
| 29 | -71.5684 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -6.6933 | 4.704E-06 | 2.1667E-09 | -5.2564E-11 | 1.048E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.0791 | mm | 0.152 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.0035 | mm | 0.204 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 116.5 | mm | 0.466 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.083 | mm | 0.216 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the lens table does not have it. The text says that the third lens group begins with the
  aperture stop, without a distance, so it is taken at the first surface of that group.
