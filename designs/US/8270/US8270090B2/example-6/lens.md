# Zoom lens, 12 elements, 5.05 to 17.42 mm, f/3.53 to 5.08

- lens: US8270090B2/example-6
- source: US8270090B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 17.42
- f_number: 3.53 to 5.08
- half_field_deg: 40.43 to 12.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 12 elements and 6 aspheric surfaces. The focal length is 5.05 to 17.42 mm at
f/3.53 to 5.08, with a half field of 40.43 to 12.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 3.53 | 40.43 | 0.6 | 9.58 | 6.64 | 1.51 | 0.94 | 4.64 |
| 2 | 9.4 | 4.39 | 22.225 | 6.13 | 4.05 | 4.46 | 3.7 | 1.97 | 3.61 |
| 3 | 17.42 | 5.08 | 12.11 | 9.68 | 0.5 | 2.05 | 6.11 | 1.79 | 3.79 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.538 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 9.675 | 2.17 | air |  |
| 3 | infinity | 8.1 | 2.00069 / 25.46 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 14.485 | 0.5 | 1.68893 / 31.16 | element 2, asphere |
| 6 | 17.071 | 2.71 | 1.76802 / 49.24 | element 3, asphere |
| 7 | -21.915 | d7 | air | asphere |
| 8 | 60.506 | 0.5 | 1.883 / 40.76 | element 4 |
| 9 | 7.091 | 1.08 | air |  |
| 10 | -12.709 | 0.45 | 1.883 / 40.76 | element 5 |
| 11 | 8.208 | 1.1 | 1.92286 / 20.88 | element 6 |
| 12 | -8266.919 | d12 | air |  |
| 13 | 9.985 | 1.53 | 1.61881 / 63.85 | element 7, asphere |
| 14 | -29.655 | 1 | air | asphere |
| 15 | infinity | d15 | air | stop |
| 16 | 9.162 | 2.39 | 1.62299 / 58.12 | element 8, asphere |
| 17 | -7.357 | 0.54 | 1.92286 / 20.88 | element 9 |
| 18 | -11.572 | d18 | air |  |
| 19 | -93.671 | 0.5 | 2.0033 / 28.27 | element 10 |
| 20 | 4.419 | 2.12 | 1.51633 / 64.14 | element 11 |
| 21 | 10.777 | d21 | air |  |
| 22 | 13.729 | 1.82 | 1.84666 / 23.78 | element 12 |
| 23 | -631.985 | d23 | air |  |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.24386E-04 | 1.66671E-06 | -6.40254E-08 | 1.62666E-09 |
| 6 | 0 | 2.60978E-04 | -4.24262E-06 | 0 | 0 |
| 7 | 0 | -3.0365E-05 | 1.069E-06 | -5.05687E-08 | 1.47006E-09 |
| 13 | 0 | -1.27245E-04 | -9.38995E-05 | 1.49223E-05 | -8.01384E-07 |
| 14 | 0 | 9.82059E-05 | -9.56113E-05 | 1.58272E-05 | -8.74864E-07 |
| 16 | 0 | -4.01115E-04 | -1.3816E-05 | 1.68533E-06 | -7.43591E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.0202 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.17 | mm | 0.0247 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.43 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 9.4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.14 | mm | 0.0206 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 17.42 | mm | 0.0697 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.32 | mm | 0.0213 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
