# Camera lens, 9 elements, 40 mm, f/2.89

- lens: US9007703B2/example-2
- source: US9007703B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 2.89
- half_field_deg: 20.48
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped
therewith, and method for manufacturing imaging lens". It has 9 elements with spherical surfaces
only. The focal length is 40 mm at f/2.89, with a half field of 20.48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.479 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.4867 | 3.4 | 1.805181 / 25.42 | element 1 |
| 2 | 52.7011 | 0.3 | air |  |
| 3 | 29.4779 | 1.9 | 1.743997 / 44.79 | element 2 |
| 4 | 13.3614 | 12.5 | air |  |
| 5 | 36.4689 | 6.1 | 1.772499 / 49.6 | element 3 |
| 6 | -17.2077 | 1.5 | 1.548141 / 45.78 | element 4 |
| 7 | 118.9407 | 2.404 | air |  |
| 8 | infinity | 7.2 | air | stop |
| 9 | -25.3642 | 1.4 | 1.740769 / 27.79 | element 5 |
| 10 | 44.3873 | 1.7 | air |  |
| 11 | -58.1179 | 3.3 | 1.651597 / 58.55 | element 6 |
| 12 | -23.8313 | 0.2 | air |  |
| 13 | 56.5111 | 3.9 | 1.740999 / 52.64 | element 7 |
| 14 | -33.0293 | 1.1 | air |  |
| 15 | -707.164 | 1.6 | 1.772499 / 49.6 | element 8 |
| 16 | 38.5522 | 0.8 | air |  |
| 17 | 58.7991 | 3 | 1.548141 / 45.78 | element 9 |
| 18 | -64.8622 | 39.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.818 | mm | 0.159 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.479 deg | 15 | mm | 0.3 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
