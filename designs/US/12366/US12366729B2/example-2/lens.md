# Telephoto lens, 18 elements, 390 mm, f/2.9

- lens: US12366729B2/example-2
- source: US12366729B2
- example: Example 2, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 390
- f_number: 2.9
- half_field_deg: 3.16
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
for manufacturing optical system". It has 18 elements with spherical surfaces only. The focal length
is 390 mm at f/2.9, with a half field of 3.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.15645 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 488.1215 | 8.7 | 1.5186 / 69.89 | element 1 |
| 2 | -1041.4766 | 0.1 | air |  |
| 3 | 198.3557 | 11 | 1.433852 / 95.25 | element 2 |
| 4 | 748.0721 | 95.6214 | air |  |
| 5 | 139.4073 | 11.5 | 1.433852 / 95.25 | element 3 |
| 6 | -398.2673 | 0.1 | air |  |
| 7 | -416.7878 | 3 | 1.68376 / 37.64 | element 4 |
| 8 | 193.0312 | 59.3389 | air |  |
| 9 | 151.2115 | 7 | 1.66382 / 27.35 | element 5 |
| 10 | -207.8119 | 0.1 | air |  |
| 11 | -213.0278 | 1.8 | 1.749504 / 35.33 | element 6 |
| 12 | 53.8659 | 8.5 | 1.49782 / 82.57 | element 7 |
| 13 | 461.5207 | 22.9652 | air |  |
| 14 | 73.7387 | 6.2 | 1.618 / 63.34 | element 8 |
| 15 | -4051.4628 | 4.1 | air |  |
| 16 | 59.7259 | 4.4 | 1.71736 / 29.57 | element 9 |
| 17 | 90.4676 | 0.9409 | air |  |
| 18 | 157.9242 | 1.8 | 1.90265 / 35.77 | element 10 |
| 19 | 42.9276 | 6.1064 | air |  |
| 20 | infinity | 7.3677 | air | stop |
| 21 | -167.1137 | 1.8 | 1.910822 / 35.25 | element 11 |
| 22 | 128.227 | 3.2883 | air |  |
| 23 | -87.1091 | 4.1 | 1.846663 / 23.78 | element 12 |
| 24 | -40.4123 | 1.8 | 1.49782 / 82.57 | element 13 |
| 25 | 196.586 | 4.6 | air |  |
| 26 | 79.1062 | 3.8 | 1.654115 / 39.68 | element 14 |
| 27 | 892.4512 | 37.2721 | air |  |
| 28 | 62.0976 | 5.5 | 1.6968 / 55.52 | element 15 |
| 29 | -569.2364 | 10 | air |  |
| 30 | infinity | 1.5 | 1.5168 / 63.88 |  |
| 31 | infinity | 0.1 | air |  |
| 32 | 71.5905 | 1.5 | 1.804 / 46.6 | element 16 |
| 33 | 30.4774 | 8.8 | 1.61266 / 44.46 | element 17 |
| 34 | -122.5264 | 5.1181 | air |  |
| 35 | -66.8928 | 1.5 | 2.000694 / 25.46 | element 18 |
| 36 | 201.582 | 53.9996 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 390 | mm | 1.56 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 53.9996 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.15645 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
