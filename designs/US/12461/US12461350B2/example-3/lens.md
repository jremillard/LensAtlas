# Telephoto lens, 7 elements, 134.5 mm, f/2

- lens: US12461350B2/example-3
- source: US12461350B2
- example: Example 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 134.5
- f_number: 2
- half_field_deg: 9.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus and method
for manufacturing the optical system, and zoom optical system, optical apparatus and method for
manufacturing the zoom optical system". It has 7 elements with spherical surfaces only. The focal
length is 134.5 mm at f/2, with a half field of 9.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.1155 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.6385 | 14 | 1.65722 / 53.95 | element 1 |
| 2 | -472.514 | 3 | 1.60342 / 38.03 | element 2 |
| 3 | 581.3292 | 6.697 | air |  |
| 4 | 47.6794 | 8 | 1.71999 / 50.27 | element 3 |
| 5 | 100.3777 | 2.893 | air |  |
| 6 | 455.0701 | 3 | 1.75692 / 31.59 | element 4 |
| 7 | 33.8823 | 10 | air |  |
| 8 | infinity | 31.515 | air | stop |
| 9 | -37.4864 | 3 | 1.68893 / 31.16 | element 5 |
| 10 | -888.7196 | 6.578 | air |  |
| 11 | -315.8841 | 5.481 | 1.76684 / 46.78 | element 6 |
| 12 | -48.1649 | 1 | air |  |
| 13 | 127.262 | 3.935 | 1.795 / 45.31 | element 7 |
| 14 | -323.149 | 63.501005 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 134.5 | mm | 0.538 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 63.5 | mm | 0.254 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.1155 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
