# Telephoto lens, 18 elements, 489.999 mm, f/4.12

- lens: US12366729B2/example-4
- source: US12366729B2
- example: Example 4, TABLE-US-00010 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 489.999
- f_number: 4.12
- half_field_deg: 2.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
for manufacturing optical system". It has 18 elements with spherical surfaces only. The focal length
is 489.999 mm at f/4.12, with a half field of 2.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.4973 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 605.7714 | 7.7 | 1.5186 / 69.89 | element 1 |
| 2 | -1237.2872 | 0.1 | air |  |
| 3 | 174.2647 | 11 | 1.433852 / 95.25 | element 2 |
| 4 | 1248.1242 | 90 | air |  |
| 5 | 139.4073 | 9.5 | 1.433852 / 95.25 | element 3 |
| 6 | -394.6806 | 0.1 | air |  |
| 7 | -416.7878 | 3 | 1.68376 / 37.64 | element 4 |
| 8 | 311.9273 | 38.0387 | air |  |
| 9 | 264.0151 | 5.5 | 1.66382 / 27.35 | element 5 |
| 10 | -220.4922 | 0.1 | air |  |
| 11 | -227.6958 | 1.8 | 1.749504 / 35.33 | element 6 |
| 12 | 61.1365 | 7 | 1.49782 / 82.57 | element 7 |
| 13 | 347.8815 | 55.7987 | air |  |
| 14 | 88.5914 | 4.7 | 1.618 / 63.34 | element 8 |
| 15 | 2512.1476 | 5.2588 | air |  |
| 16 | 55.3644 | 3.4 | 1.71736 / 29.57 | element 9 |
| 17 | 486.2738 | 1.8 | 1.90265 / 35.77 | element 10 |
| 18 | 40.1605 | 4.5377 | air |  |
| 19 | infinity | 7.1393 | air | stop |
| 20 | -128.7433 | 1.8 | 1.910822 / 35.25 | element 11 |
| 21 | 138.3499 | 1.7366 | air |  |
| 22 | -99.4862 | 3.6 | 1.846663 / 23.78 | element 12 |
| 23 | -40.3762 | 1.8 | 1.49782 / 82.57 | element 13 |
| 24 | 210.1593 | 4.6 | air |  |
| 25 | 95.7887 | 2.8 | 1.654115 / 39.68 | element 14 |
| 26 | 940.3466 | 47.9268 | air |  |
| 27 | 60.3348 | 6.5 | 1.7725 / 49.62 | element 15 |
| 28 | -164.6556 | 12.4211 | air |  |
| 29 | infinity | 1.5 | 1.5168 / 63.88 |  |
| 30 | infinity | 1.5214 | air |  |
| 31 | -554.1343 | 1.5 | 1.72916 / 54.61 | element 16 |
| 32 | 26.9921 | 9.8 | 1.61266 / 44.46 | element 17 |
| 33 | -33.4928 | 1.5 | 2.000694 / 25.46 | element 18 |
| 34 | -1558.9711 | 49.8394 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 489.9988 | mm | 1.96 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 49.8394 | mm | 0.245 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.4973 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
