# Zoom lens, 16 elements, 24.72 to 116.5 mm, f/3.6 to 5.9

- lens: US7209299B2/example-2
- source: US7209299B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 116.5
- f_number: 3.6 to 5.9
- half_field_deg: 42.58 to 10.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Vibration reduction zoom lens system". It has 16
elements and 2 aspheric surfaces. The focal length is 24.72 to 116.5 mm at f/3.6 to 5.9, with a half
field of 42.58 to 10.12 degrees. The table gives 3 positions.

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
| 1 | 24.72 | 3.604 | 42.58 | 2.1554 | 19.4169 | 2.5228 | 16.8651 | 38.511438 |
| 2 | 70 | not given | not given | 21.811 | 6.5437 | 15.6452 | 3.7427 | 51.634387 |
| 3 | 116.5 | 5.903 | 10.12 | 34.7047 | 2.6783 | 18.5267 | 0.8612 | 54.515944 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 187.4154 | 1.9 | 1.84666 / 23.78 | element 1 |
| 2 | 60.4398 | 7.1 | 1.755 / 52.32 | element 2 |
| 3 | 809.3772 | 0.1 | air |  |
| 4 | 51.111 | 4.9 | 1.816 / 46.63 | element 3 |
| 5 | 131.22 | d5 | air |  |
| 6 | 122.647 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 122.647 | 1.15 | 1.83481 / 42.72 | element 5 |
| 8 | 13.7545 | 6.5 | air |  |
| 9 | -54.5024 | 0.9 | 1.83481 / 42.72 | element 6 |
| 10 | 40.4384 | 0.1 | air |  |
| 11 | 26.0771 | 5.35 | 1.78472 / 25.68 | element 7 |
| 12 | -26.6656 | 0.13 | air |  |
| 13 | -25.0155 | 0.9 | 1.83481 / 42.72 | element 8 |
| 14 | -9999 | d14 | air |  |
| 15 | 32.4485 | 0.8 | 1.805182 / 25.41 | element 9 |
| 16 | 18.3178 | 4.6 | 1.497 / 81.61 | element 10 |
| 17 | -31.0784 | 2 | air |  |
| 18 | 27.2189 | 2.2 | 1.5168 / 64.1 | element 11, asphere |
| 19 | 143.4442 | d19 | air |  |
| 20 | -69.6687 | 2.5 | 1.84666 / 23.78 | element 12 |
| 21 | -19.9954 | 0.1 | air |  |
| 22 | -19.1927 | 0.8 | 1.83481 / 42.72 | element 13 |
| 23 | 95.9919 | d23 | air |  |
| 24 | 172.0254 | 6 | 1.497 / 81.61 | element 14 |
| 25 | -25.0691 | 0.1 | air |  |
| 26 | 73.9596 | 4.9 | 1.48749 / 70.24 | element 15 |
| 27 | -45.895 | 4.2246 | air |  |
| 28 | -22.809 | 1.1 | 1.84666 / 23.78 | element 16 |
| 29 | -68.9305 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -7.2822 | 4.4929E-06 | 7.4142E-10 | -4.2168E-11 | 1.1193E-13 | 7.0252E-18 |
| 18 | 0.0063 | -9.6879E-07 | 2.1207E-08 | -3.8609E-10 | 2.7728E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.5116 | mm | 0.154 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.6341 | mm | 0.207 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 116.5 | mm | 0.466 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.5154 | mm | 0.218 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the lens table does not have it. The text says that the third lens group begins with the
  aperture stop, without a distance, so it is taken at the first surface of that group.
