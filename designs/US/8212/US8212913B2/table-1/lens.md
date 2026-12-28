# Zoom lens, 12 elements, 4.753 to 82.497 mm, f/2.92 to 4.53

- lens: US8212913B2/table-1
- source: US8212913B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.753 to 82.497
- f_number: 2.92 to 4.53
- half_field_deg: 38.55 to 2.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 4 aspheric surfaces. The focal length is 4.753 to 82.497 mm at f/2.92 to
4.53, with a half field of 38.55 to 2.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7534 | 2.92069 | 38.5536 | 0.6 | 29.4567 | 7.529 | 4.9408 |
| 2 | 33.0021 | 3.3675 | 6.28 | 25.2043 | 3.5367 | 7.2346 | 11.1907 |
| 3 | 82.4966 | 4.53189 | 2.4683 | 31.3189 | 2.1 | 21.4185 | 2.7891 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.64325 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 31.58521 | 5.261 | 1.497 / 81.6 | element 2 |
| 3 | -1061.17596 | 0.15 | air |  |
| 4 | 29.08415 | 3.1209 | 1.62299 / 58.1 | element 3 |
| 5 | 72.43838 | d5 | air |  |
| 6 | 59.37976 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 7.29817 | 4.3028 | air |  |
| 8 | -21.73416 | 0.55 | 1.66547 / 55.2 | element 5, asphere |
| 9 | 21.59312 | 0.8334 | air | asphere |
| 10 | 16.27273 | 2 | 1.847 / 23.8 | element 6 |
| 11 | -94.63452 | 0.55 | 1.67839 / 56.4 | element 7 |
| 12 | 150.58846 | d12 | air |  |
| 13 | infinity | 0.9625 | air | stop |
| 14 | 8.63264 | 1.7591 | 1.6968 / 55.5 | element 8 |
| 15 | 79.68736 | 2.5038 | air |  |
| 16 | 10.86684 | 1.4576 | 1.66547 / 55.2 | element 9, asphere |
| 17 | -34.20392 | 0.4492 | 1.71736 / 29.5 | element 10 |
| 18 | 7.0686 | d18 | air |  |
| 19 | 14.22294 | 2.8874 | 1.60602 / 57.4 | element 11, asphere |
| 20 | -10.4912 | 0.5498 | 1.68893 / 31.2 | element 12 |
| 21 | -38.38846 | d21 | air |  |
| 22 | infinity | 1.466 | 1.5168 / 64.2 |  |
| 23 | infinity | 0.87 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 5.16837E-04 | -1.16027E-05 | 8.19383E-08 | -2.99586E-10 |
| 9 | 0 | 4.51155E-04 | -1.23854E-05 | 5.73288E-08 | 3.35789E-10 |
| 16 | 0 | -3.72625E-04 | -6.48765E-07 | -6.94633E-07 | 2.0991E-08 |
| 19 | 0 | -1.42065E-05 | 1.20467E-06 | -1.00763E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7534 | mm | 0.019 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5536 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 33.0021 | mm | 0.132 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.28 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 82.4966 | mm | 0.33 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.4683 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
