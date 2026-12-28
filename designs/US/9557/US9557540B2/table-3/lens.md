# Telephoto lens, 19 elements, 392.014 mm, f/5.68

- lens: US9557540B2/table-3
- source: US9557540B2
- example: Table 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.014
- f_number: 5.68
- half_field_deg: 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Plurality of imaging optical systems and
image pickup apparatus using the same". It has 19 elements with spherical surfaces only. The focal
length is 392.014 mm at f/5.68, with a half field of 1.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.798 | 5.5 | 1.48749 / 70.23 | element 1 |
| 2 | 192.463 | 31.336 | air |  |
| 3 | 67.537 | 11.6 | 1.497 / 81.54 | element 2 |
| 4 | -650.917 | 2 | 1.734 / 51.47 | element 3 |
| 5 | 292.344 | 27.708 | air |  |
| 6 | 86.044 | 2 | 1.834 / 37.16 | element 4 |
| 7 | 41.513 | 9.8 | 1.48749 / 70.23 | element 5 |
| 8 | -234.925 | 1.115 | air |  |
| 9 | 49.5 | 7.9 | 1.43875 / 94.93 | element 6 |
| 10 | -120.588 | 2 | 1.755 / 52.32 | element 7 |
| 11 | 85.25 | 3.176 | air |  |
| 12 | -159.12 | 2 | 1.8044 / 39.59 | element 8 |
| 13 | 185.28 | 3.5 | 1.8081 / 22.76 | element 9 |
| 14 | -182.761 | 13.755 | air |  |
| 15 | infinity | 11.28 | air | stop |
| 16 | 101.605 | 2.2 | 1.69895 / 30.13 | element 10 |
| 17 | -89.326 | 1 | 1.816 / 46.62 | element 11 |
| 18 | 34.78 | 16.121 | air |  |
| 19 | -144.791 | 1 | 1.92286 / 18.9 | element 12 |
| 20 | 38.776 | 5.3 | 1.84666 / 23.78 | element 13 |
| 21 | -59.7 | 3.1 | air |  |
| 22 | -328.811 | 3.3 | 1.84666 / 23.78 | element 14 |
| 23 | -34.76 | 0.1 | air |  |
| 24 | -34.76 | 0.9 | 1.7725 / 49.6 | element 15 |
| 25 | 55.939 | 1.692 | air |  |
| 26 | -199.51 | 0.8 | 1.7725 / 49.6 | element 16 |
| 27 | 46.239 | 3 | air |  |
| 28 | 51.079 | 12 | 1.64769 / 33.79 | element 17 |
| 29 | -32.908 | 1.2 | 1.84666 / 23.78 | element 18 |
| 30 | -119.52 | 29.615 | air |  |
| 31 | 37.374 | 5 | 1.51633 / 64.14 | element 19 |
| 32 | 226.417 | 32.952791 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.014 | mm | 1.57 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 32.938 | mm | 0.196 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
