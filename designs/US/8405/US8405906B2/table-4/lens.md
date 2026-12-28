# Camera lens, 19 elements, 71.4 mm, f/2.9

- lens: US8405906B2/table-4
- source: US8405906B2
- example: Table 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.4
- f_number: 2.9
- half_field_deg: 17.09
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus, and method
for manufacturing zoom lens system". It has 19 elements with spherical surfaces only. The focal
length is 71.4 mm at f/2.9, with a half field of 17.09 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.09 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.3991 | 2 | 1.85026 / 32.35 | element 1 |
| 2 | 69.5163 | 10 | 1.49782 / 82.52 | element 2 |
| 3 | 1018.552 | 0.1 | air |  |
| 4 | 78.6963 | 8 | 1.49782 / 82.52 | element 3 |
| 5 | 724.9624 | 0.1 | air |  |
| 6 | 99.2266 | 6 | 1.603001 / 65.46 | element 4 |
| 7 | 578.6701 | 2 | air |  |
| 8 | 265.58 | 1.8 | 1.834 / 37.16 | element 5 |
| 9 | 33.0667 | 9.019 | air |  |
| 10 | -67.3753 | 1.8 | 1.49782 / 82.52 | element 6 |
| 11 | 40.5532 | 6 | 1.84666 / 23.78 | element 7 |
| 12 | 1668.2091 | 4.293 | air |  |
| 13 | -48.6403 | 1.8 | 1.618 / 63.37 | element 8 |
| 14 | -792.4848 | 29.477 | air |  |
| 15 | -14921.701 | 4 | 1.76684 / 46.8 | element 9 |
| 16 | -88.3869 | 0.1 | air |  |
| 17 | 102.6474 | 8 | 1.49782 / 82.52 | element 10 |
| 18 | -61.2775 | 2 | 1.85026 / 32.35 | element 11 |
| 19 | -200.0915 | 18.951 | air |  |
| 20 | infinity | 1 | air | stop |
| 21 | 60 | 2 | 1.85026 / 32.35 | element 12 |
| 22 | 45.3031 | 8 | 1.49782 / 82.52 | element 13 |
| 23 | 1316.1848 | 35 | air |  |
| 24 | -149.1501 | 4 | 1.834 / 37.16 | element 14 |
| 25 | -45.8221 | 1.5 | 1.603001 / 65.46 | element 15 |
| 26 | 65.4819 | 5 | air |  |
| 27 | 124.1362 | 2 | 1.85026 / 32.35 | element 16 |
| 28 | 50.939 | 7 | 1.49782 / 82.52 | element 17 |
| 29 | -97.6523 | 0.1 | air |  |
| 30 | 46.699 | 7 | 1.49782 / 82.52 | element 18 |
| 31 | -298.0953 | 16.171 | air |  |
| 32 | -58.0666 | 2 | 1.696797 / 55.52 | element 19 |
| 33 | -127.9529 | 52.968558 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.4 | mm | 0.286 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 52.969 | mm | 0.212 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.09 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
