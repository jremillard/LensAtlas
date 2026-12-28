# Telephoto lens, 19 elements, 587.998 mm, f/4.11

- lens: US12399353B2/example-5
- source: US12399353B2
- example: Example 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 587.998
- f_number: 4.11
- half_field_deg: 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus and method
for manufacturing the optical system". It has 19 elements with spherical surfaces only. The focal
length is 587.998 mm at f/4.11, with a half field of 2.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.09971 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 320.9434 | 9.6 | 1.5186 / 69.89 | element 1 |
| 2 | 1936.3786 | 40 | air |  |
| 3 | 197.3125 | 12.4 | 1.433837 / 95.16 | element 2 |
| 4 | 1249.9826 | 92.9991 | air |  |
| 5 | 139.4073 | 11.2 | 1.433837 / 95.16 | element 3 |
| 6 | -595.5149 | 0.1 | air |  |
| 7 | -679.6046 | 2.7 | 1.77047 / 29.74 | element 4 |
| 8 | 257.1482 | 46.6155 | air |  |
| 9 | 111.7807 | 8.9 | 1.66382 / 27.35 | element 5 |
| 10 | -211.8183 | 0.1 | air |  |
| 11 | -214.3458 | 1.8 | 1.720467 / 34.71 | element 6 |
| 12 | 63.9295 | 8 | 1.437001 / 95.1 | element 7 |
| 13 | 643.8176 | 11.7675 | air |  |
| 14 | 78.4833 | 5.5 | 1.49782 / 82.57 | element 8 |
| 15 | 379.7982 | 4.7905 | air |  |
| 16 | 1600.817 | 1.5 | 1.7725 / 49.62 | element 9 |
| 17 | 54.9089 | 13.3307 | air |  |
| 18 | infinity | 46.4752 | air | stop |
| 19 | 149.0722 | 3.5 | 1.552981 / 55.07 | element 10 |
| 20 | -96.248 | 4.5 | air |  |
| 21 | 114.2466 | 3 | 1.922859 / 20.88 | element 11 |
| 22 | -195.3936 | 1.2 | 1.49782 / 82.57 | element 12 |
| 23 | 27.7113 | 4.6409 | air |  |
| 24 | -60.3668 | 1.2 | 1.72916 / 54.61 | element 13 |
| 25 | 78.7651 | 4.925 | air |  |
| 26 | 43.5209 | 1.5 | 1.6968 / 55.52 | element 14 |
| 27 | 26.5639 | 5.7 | 1.654115 / 39.68 | element 15 |
| 28 | -233.7026 | 0.1 | air |  |
| 29 | 71.9613 | 5 | 1.654115 / 39.68 | element 16 |
| 30 | -41.4429 | 1.5 | 1.80809 / 22.74 | element 17 |
| 31 | 171.1519 | 25.5905 | air |  |
| 32 | 63.7147 | 7.5 | 1.60342 / 38.03 | element 18 |
| 33 | -38.1075 | 1.5 | 1.910822 / 35.25 | element 19 |
| 34 | 300.4346 | 49.672742 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 587.99791 | mm | 2.35 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 49.6725 | mm | 0.294 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.09971 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
