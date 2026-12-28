# Camera lens, 13 elements, 108.45 mm, f/2.06

- lens: US10274704B2/example-6
- source: US10274704B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 108.45
- f_number: 2.06
- half_field_deg: 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements with spherical surfaces only. The focal length is 108.45 mm at f/2.06, with a half field
of 14.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.6984 | 4.4102 | 1.883 / 40.76 | element 1 |
| 2 | 732.2274 | 0.0916 | air |  |
| 3 | 74.5741 | 3.23 | 1.5168 / 64.2 | element 2 |
| 4 | 54.8374 | 5.5204 | 1.72366 / 55.32 | element 3 |
| 5 | 154.0016 | 2.6253 | air |  |
| 6 | 9667.1715 | 2.1762 | 1.62992 / 35.01 | element 4 |
| 7 | 36.7805 | 9.6345 | 1.53775 / 74.7 | element 5 |
| 8 | -617.5831 | 8.1424 | air |  |
| 9 | infinity | 4.8056 | air | stop |
| 10 | -302.0827 | 3.1284 | 1.95906 / 17.47 | element 6 |
| 11 | -64.3972 | 1.298 | 1.8515 / 40.78 | element 7 |
| 12 | 51.2655 | 19.5936 | air |  |
| 13 | -165.734 | 4.426 | 1.53775 / 74.7 | element 8 |
| 14 | -39.071 | 1.5407 | 1.68893 / 31.07 | element 9 |
| 15 | -61.1346 | 0.0457 | air |  |
| 16 | 57.8453 | 9.6696 | 1.59522 / 67.73 | element 10 |
| 17 | -35.6863 | 1.7485 | 1.72825 / 28.46 | element 11 |
| 18 | 109.5262 | 12.77 | air |  |
| 19 | 166.2597 | 6.8084 | 2.001 / 29.13 | element 12 |
| 20 | -70.0666 | 14.0757 | air |  |
| 21 | -45.1738 | 1.6096 | 1.5168 / 64.2 | element 13 |
| 22 | 148.8755 | 25.3489 | air |  |
| 23 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 24 | infinity | 1.011 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 108.45 | mm | 0.434 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 28.47 | mm | 0.114 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
