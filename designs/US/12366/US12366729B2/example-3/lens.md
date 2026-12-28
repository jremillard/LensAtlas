# Telephoto lens, 17 elements, 298.395 mm, f/2.9

- lens: US12366729B2/example-3
- source: US12366729B2
- example: Example 3, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 298.395
- f_number: 2.9
- half_field_deg: 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
for manufacturing optical system". It has 17 elements with spherical surfaces only. The focal length
is 298.395 mm at f/2.9, with a half field of 4.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.122 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 444.6622 | 5.8 | 1.5186 / 69.89 | element 1 |
| 2 | -1805.3921 | 0.3 | air |  |
| 3 | 118.6028 | 10.8 | 1.433852 / 95.25 | element 2 |
| 4 | 266.7981 | 56 | air |  |
| 5 | 103.1499 | 10 | 1.433852 / 95.25 | element 3 |
| 6 | 5183.3946 | 1.5214 | air |  |
| 7 | 106.1505 | 6.5 | 1.66382 / 27.35 | element 4 |
| 8 | 190.2018 | 6.5352 | air |  |
| 9 | 1830.9853 | 2.4 | 1.749505 / 35.33 | element 5 |
| 10 | 49.1468 | 7.2 | 1.49782 / 82.57 | element 6 |
| 11 | 102.2136 | 26.5599 | air |  |
| 12 | 76.9272 | 5.7 | 1.59349 / 66.99 | element 7 |
| 13 | 1556.3561 | 3.8258 | air |  |
| 14 | -18858.339 | 2 | 1.48749 / 70.31 | element 8 |
| 15 | 108.9124 | 4 | 1.90366 / 31.27 | element 9 |
| 16 | 67.162 | 7.078 | air |  |
| 17 | infinity | 2.9427 | air | stop |
| 18 | 3164.6712 | 4.4048 | 1.84666 / 23.8 | element 10 |
| 19 | -80.2517 | 1.7 | 1.673 / 38.15 | element 11 |
| 20 | 80.2854 | 4.8902 | air |  |
| 21 | -82.7984 | 1.7 | 1.744 / 44.81 | element 12 |
| 22 | -141.1755 | 3 | air |  |
| 23 | 98.5101 | 2.4324 | 1.66446 / 35.87 | element 13 |
| 24 | 182.7877 | 42.0611 | air |  |
| 25 | 97.7414 | 6.5 | 1.72916 / 54.61 | element 14 |
| 26 | -177.4418 | 4.7096 | air |  |
| 27 | infinity | 1.5 | 1.5168 / 64.14 |  |
| 28 | infinity | 8.9266 | air |  |
| 29 | 118.9502 | 2.4 | 1.72 / 43.61 | element 15 |
| 30 | 32.2853 | 9.9123 | 1.673 / 38.15 | element 16 |
| 31 | -907.3884 | 3.5 | air |  |
| 32 | -99.618 | 1.7 | 2.001 / 29.12 | element 17 |
| 33 | 400 | 54.5012 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 298.3953 | mm | 1.19 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 54.5012 | mm | 0.218 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 4.122 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
