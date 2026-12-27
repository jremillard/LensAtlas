# Zoom lens, 12 elements, 4.299 to 24.475 mm, f/1.65 to 3.43

- lens: US10114201B2/example-1
- source: US10114201B2
- example: Practical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.299 to 24.475
- f_number: 1.65 to 3.43
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, image capturing device". It has 12 elements and 6 aspheric surfaces. The focal length is
4.299 to 24.475 mm at f/1.65 to 3.43, with a half field of 31.7 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.2988 | 1.64736 | 31.70005 | 34.1722 | 1.6117 | 2.583 | 5.428672 |
| 2 | 10.5259 | 2.37791 | 31.70005 | 9.8509 | 6.4025 | 5.4532 | 5.428821 |
| 3 | 24.4754 | 3.42659 | 31.70005 | 0.3 | 14.3322 | 11.9459 | 5.428947 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.6827 | 1.4 | 1.7725 / 49.6 | element 1 |
| 2 | 13.0034 | 5.6854 | air |  |
| 3 | 61.5375 | 0.8 | 1.83481 / 42.7 | element 2 |
| 4 | 24.3609 | 3.4586 | air |  |
| 5 | -45.7578 | 0.85 | 1.48749 / 70.4 | element 3 |
| 6 | 18.9126 | 3.8283 | 1.92286 / 20.9 | element 4 |
| 7 | 246.3047 | 2.3403 | air |  |
| 8 | -20.9343 | 0.75 | 1.83481 / 42.7 | element 5 |
| 9 | -53.8408 | d9 | air |  |
| 10 | 15.7596 | 4.9081 | 1.55352 / 71.4 | element 6, asphere |
| 11 | -32.1023 | 1.7275 | air | asphere |
| 12 | infinity | 1.1423 | air | stop |
| 13 | 36.1728 | 0.7 | 1.834 / 37.3 | element 7 |
| 14 | 12.6231 | 5.8093 | 1.497 / 81.6 | element 8 |
| 15 | -16.5087 | 0.2 | air |  |
| 16 | 22.0494 | 3.5807 | 1.59282 / 68.6 | element 9 |
| 17 | -20.0167 | 0.6 | 1.834 / 37.3 | element 10 |
| 18 | 99.4693 | d18 | air |  |
| 19 | 49.0684 | 0.8094 | 1.684 / 31.3 | element 11, asphere |
| 20 | 7.1221 | d20 | air | asphere |
| 21 | 22.4046 | 3.1822 | 1.81607 / 24.1 | element 12, asphere |
| 22 | -24.6144 | d22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -5.54358E-05 | -6.35007E-07 | 1.51138E-08 | -2.12751E-10 | 0 |
| 11 | 0 | 6.10526E-05 | -6.65229E-07 | 1.4703E-08 | -2.05051E-10 | 0 |
| 19 | 0 | -1.05107E-03 | 6.25946E-05 | -2.24934E-06 | 3.69404E-08 | 0 |
| 20 | 0 | -1.25506E-03 | 6.71008E-05 | -2.70719E-06 | 4.54076E-08 | 1.0012E-10 |
| 21 | 0 | 7.90937E-05 | -8.10335E-07 | 1.05011E-07 | -1.1984E-09 | 0 |
| 22 | 0 | 1.46056E-04 | -1.9484E-06 | 1.33941E-07 | -1.46093E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2988 | mm | 0.0172 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.42873 | mm | 0.0217 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.70005 deg, position 1 | 4.7 | mm | 0.094 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.5259 | mm | 0.0421 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.42873 | mm | 0.0217 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 24.4754 | mm | 0.0979 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.42873 | mm | 0.0217 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 2.37828). The patent means something else, or the number was misread.
