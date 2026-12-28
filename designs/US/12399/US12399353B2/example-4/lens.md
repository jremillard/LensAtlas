# Telephoto lens, 19 elements, 588 mm, f/4.0999

- lens: US12399353B2/example-4
- source: US12399353B2
- example: Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 588
- f_number: 4.0999
- half_field_deg: 2.08
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus and method
for manufacturing the optical system". It has 19 elements with spherical surfaces only. The focal
length is 588 mm at f/4.1, with a half field of 2.08 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.07659 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 320.0114 | 9.4987 | 1.48749 / 70.32 | element 1 |
| 2 | 1556.2771 | 70 | air |  |
| 3 | 200 | 14.7065 | 1.433837 / 95.16 | element 2 |
| 4 | -1850.8679 | 66.5961 | air |  |
| 5 | 112.1065 | 14.0539 | 1.433837 / 95.16 | element 3 |
| 6 | -411.9826 | 3.0994 | air |  |
| 7 | -271.7122 | 2.6 | 1.749504 / 35.33 | element 4 |
| 8 | 273.207 | 41.9524 | air |  |
| 9 | -276.2752 | 2.9954 | 1.66382 / 27.35 | element 5 |
| 10 | -151.1038 | 0.1 | air |  |
| 11 | 165.8791 | 1.9 | 1.8044 / 39.61 | element 6 |
| 12 | 56.1791 | 10 | 1.437001 / 95.1 | element 7 |
| 13 | 246.7321 | 15.5701 | air |  |
| 14 | 72.7085 | 5 | 1.627496 / 59.24 | element 8 |
| 15 | 437.2023 | 4.2356 | air |  |
| 16 | 608.4245 | 1.4 | 1.8044 / 39.61 | element 9 |
| 17 | 59.242 | 15.3905 | air |  |
| 18 | 1662.7369 | 3 | 1.80809 / 22.74 | element 10 |
| 19 | -268.2959 | 7.9411 | air |  |
| 20 | infinity | 6.5 | air | stop |
| 21 | 173.1949 | 4.4983 | 1.846663 / 23.78 | element 11 |
| 22 | -93.9126 | 1.2 | 1.755 / 52.33 | element 12 |
| 23 | 68.9486 | 3.7146 | air |  |
| 24 | -79.9737 | 1.2 | 1.72916 / 54.61 | element 13 |
| 25 | 319.8993 | 8.0984 | air |  |
| 26 | 65.6157 | 3.8964 | 1.64769 / 33.72 | element 14 |
| 27 | -6303.3612 | 57.0554 | air |  |
| 28 | 1057.7056 | 6.4549 | 1.77047 / 29.74 | element 15 |
| 29 | -30.539 | 1.26 | 1.92286 / 20.88 | element 16 |
| 30 | -363.686 | 0.1 | air |  |
| 31 | 143.0814 | 7.4994 | 1.59551 / 39.21 | element 17 |
| 32 | -33.2229 | 1.2 | 1.49782 / 82.57 | element 18 |
| 33 | -1263.0104 | 19.818 | air |  |
| 34 | -48.8063 | 1.2 | 1.8485 / 43.79 | element 19 |
| 35 | -70.0018 | 8.7649 | air |  |
| 36 | infinity | 2 | 1.5168 / 64.13 |  |
| 37 | infinity | 32.954713 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 587.9997 | mm | 2.35 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 33.4999 | mm | 0.294 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.07659 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
- **Doubtful value** `bf` (calculated 32.9547): printed Bf 33.4999 (consistent with TL 457.9999)
  disagrees with the paraxial focus 32.955 of the printed table, whose f matches.
