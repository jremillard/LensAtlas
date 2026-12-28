# Telephoto lens, 17 elements, 390 mm, f/2.9

- lens: US12366729B2/example-7
- source: US12366729B2
- example: Example 7, TABLE-US-00019 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 390
- f_number: 2.9
- half_field_deg: 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
for manufacturing optical system". It has 17 elements with spherical surfaces only. The focal length
is 390 mm at f/2.9, with a half field of 3.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.14795 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 439.8093 | 8.2 | 1.5186 / 69.89 | element 1 |
| 2 | -1741.2521 | 0.1 | air |  |
| 3 | 222.5379 | 12 | 1.433852 / 95.25 | element 2 |
| 4 | 1393.9654 | 97.1809 | air |  |
| 5 | 139.4073 | 11 | 1.433852 / 95.25 | element 3 |
| 6 | -380.4635 | 0.105 | air |  |
| 7 | -416.7878 | 3 | 1.68376 / 37.64 | element 4 |
| 8 | 192.2903 | 59.0562 | air |  |
| 9 | 102.4273 | 6.6 | 1.66382 / 27.35 | element 5 |
| 10 | -401.4769 | 0.1362 | air |  |
| 11 | -360.0793 | 1.8 | 1.737999 / 32.26 | element 6 |
| 12 | 58.7393 | 8.8 | 1.49782 / 82.57 | element 7 |
| 13 | 1167.4655 | 16.0689 | air |  |
| 14 | 83.8395 | 6.2 | 1.49782 / 82.57 | element 8 |
| 15 | 10090.064 | 4.1 | air |  |
| 16 | 690.6259 | 1.8 | 1.755 / 52.33 | element 9 |
| 17 | 60.0805 | 14.2286 | air |  |
| 18 | infinity | 7.0861 | air | stop |
| 19 | -246.8276 | 1.8 | 1.910822 / 35.25 | element 10 |
| 20 | 116.7166 | 3.8112 | air |  |
| 21 | -73.3878 | 4.1 | 1.846663 / 23.78 | element 11 |
| 22 | -39.7299 | 1.8 | 1.49782 / 82.57 | element 12 |
| 23 | 433.0885 | 4.6 | air |  |
| 24 | 89.2307 | 3.8 | 1.61266 / 44.46 | element 13 |
| 25 | -1734.6597 | 40.2586 | air |  |
| 26 | 55.6338 | 5.5 | 1.6968 / 55.52 | element 14 |
| 27 | -779.8112 | 10 | air |  |
| 28 | infinity | 1.5 | 1.5168 / 63.88 |  |
| 29 | infinity | 0.1 | air |  |
| 30 | 63.5589 | 1.5 | 1.804 / 46.6 | element 15 |
| 31 | 26.0339 | 8.8 | 1.61266 / 44.46 | element 16 |
| 32 | -212.3772 | 4.7866 | air |  |
| 33 | -69.8293 | 1.5 | 2.000694 / 25.46 | element 17 |
| 34 | 198.2621 | 54.0003 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 390 | mm | 1.56 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 54.0003 | mm | 0.216 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.14795 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
