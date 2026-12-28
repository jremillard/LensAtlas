# Telephoto lens, 14 elements, 85 mm, f/3.6

- lens: US8031409B2/table-4
- source: US8031409B2
- example: Table 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 3.6
- half_field_deg: 9.55
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Imaging lens, optical device thereof, and
method for manufacturing imaging lens". It has 14 elements with spherical surfaces only. The focal
length is 85 mm at f/3.6, with a half field of 9.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.5503 | 4 | 1.772499 / 49.6 | element 1 |
| 2 | -102.5923 | 0.1 | air |  |
| 3 | 40.3226 | 3 | 1.603112 / 60.64 | element 2 |
| 4 | 161.8931 | 1.2 | air |  |
| 5 | -198.2614 | 1.3 | 1.717362 / 29.52 | element 3 |
| 6 | 25.8028 | 3.5 | 1.743997 / 44.78 | element 4 |
| 7 | 260.612 | 2.48182 | air |  |
| 8 | 51.7013 | 1.3 | 1.5168 / 64.12 | element 5 |
| 9 | 20.5649 | 3.3 | air |  |
| 10 | -38.0996 | 1.3 | 1.5168 / 64.12 | element 6 |
| 11 | 29.0031 | 1.7 | 1.84666 / 23.78 | element 7 |
| 12 | 55.4855 | 17.57212 | air |  |
| 13 | infinity | 16.2106 | air | stop |
| 14 | 396.7224 | 2.5 | 1.49782 / 82.56 | element 8 |
| 15 | -69.1295 | 0.1 | air |  |
| 16 | 34.9897 | 1.3 | 1.84666 / 23.78 | element 9 |
| 17 | 19.904 | 4.5 | 1.607379 / 56.81 | element 10 |
| 18 | -66.9784 | 3.38562 | air |  |
| 19 | 477.6668 | 1.3 | 1.834 / 37.16 | element 11 |
| 20 | 18.0165 | 2.5 | 1.84666 / 23.78 | element 12 |
| 21 | 30.7025 | 7.52193 | air |  |
| 22 | -23.029 | 1.5 | 1.518229 / 58.9 | element 13 |
| 23 | -42.6798 | 0.1 | air |  |
| 24 | 70.7338 | 3.5 | 1.785896 / 44.2 | element 14 |
| 25 | -80.8632 | 43.26878 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 43.26878 | mm | 0.173 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: back focus,
  thicknesses, distance to the image.
