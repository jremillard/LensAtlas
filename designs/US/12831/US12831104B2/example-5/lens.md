# Camera lens, 14 elements, 68.369 mm, f/1.85

- lens: US12831104B2/example-5
- source: US12831104B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 68.369
- f_number: 1.85
- half_field_deg: 17.54
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 14 elements with spherical surfaces only. The focal length
is 68.369 mm at f/1.85, with a half field of 17.54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.5415 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.3605 | 3.581 | 1.9229 / 18.9 | element 1 |
| 2 | 259.4789 | 2 | air |  |
| 3 | 64.8154 | 7.756 | 1.7495 / 35.28 | element 2 |
| 4 | -305.8877 | 1 | 1.9229 / 18.9 | element 3 |
| 5 | 89.4171 | 9.65 | air |  |
| 6 | 42.6939 | 1 | 1.9037 / 31.34 | element 4 |
| 7 | 24.8498 | 8.072 | 1.6584 / 50.88 | element 5 |
| 8 | 195.3643 | 2.647 | air |  |
| 9 | infinity | 2.021 | air | stop |
| 10 | -123.7398 | 2.263 | 1.859 / 22.73 | element 6 |
| 11 | -60.4222 | 1 | 1.5225 / 59.84 | element 7 |
| 12 | 34.0422 | 20.093 | air |  |
| 13 | 35.0724 | 8.638 | 1.6584 / 50.88 | element 8 |
| 14 | -72.0999 | 0.816 | air |  |
| 15 | -53.1994 | 6.085 | 2.0033 / 28.27 | element 9 |
| 16 | -57.0661 | 1.418 | air |  |
| 17 | 200 | 4.047 | 1.5503 / 75.5 | element 10 |
| 18 | -70 | 1 | 1.7888 / 28.43 | element 11 |
| 19 | 88.7178 | 5.496 | air |  |
| 20 | 146.9186 | 1 | 1.7847 / 26.29 | element 12 |
| 21 | 35.2338 | 8.408 | 2.001 / 29.14 | element 13 |
| 22 | -294.1634 | 5.492 | air |  |
| 23 | -25.418 | 1 | 1.6889 / 31.07 | element 14 |
| 24 | -199.9991 | 9 | air |  |
| 25 | infinity | 1.6 | 1.5168 / 63.88 |  |
| 26 | infinity | 1.009549 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68.369 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
