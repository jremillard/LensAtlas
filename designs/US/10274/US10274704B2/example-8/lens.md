# Camera lens, 13 elements, 96.69 mm, f/2.47

- lens: US10274704B2/example-8
- source: US10274704B2
- example: Example 8, TABLE-US-00022 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 96.69
- f_number: 2.47
- half_field_deg: 16.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements with spherical surfaces only. The focal length is 96.69 mm at f/2.47, with a half field
of 16.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.0791 | 3.6536 | 1.755 / 52.32 | element 1 |
| 2 | 582.1007 | 0.009 | air |  |
| 3 | 84.2893 | 1.7494 | 1.5168 / 64.2 | element 2 |
| 4 | 44.6695 | 5.2204 | 1.883 / 40.76 | element 3 |
| 5 | 121.3438 | 1.9515 | air |  |
| 6 | 351.0534 | 1.7839 | 1.6398 / 34.47 | element 4 |
| 7 | 28.4561 | 9.7577 | 1.53775 / 74.7 | element 5 |
| 8 | 7722.3452 | 4.5671 | air |  |
| 9 | infinity | 3.9146 | air | stop |
| 10 | -332.6098 | 2.7206 | 1.95906 / 17.47 | element 6 |
| 11 | -65.0147 | 1.1831 | 1.8515 / 40.78 | element 7 |
| 12 | 48.9277 | 18.0916 | air |  |
| 13 | -106.6363 | 4.1847 | 1.53775 / 74.7 | element 8 |
| 14 | -31.3357 | 1.4351 | 1.68893 / 31.07 | element 9 |
| 15 | -63.8641 | 0.0433 | air |  |
| 16 | 50.0226 | 12.1894 | 1.59522 / 67.73 | element 10 |
| 17 | -39.328 | 1.8709 | 1.72151 / 29.23 | element 11 |
| 18 | 94.1394 | 7.1162 | air |  |
| 19 | 142.3173 | 6.5254 | 2.001 / 29.13 | element 12 |
| 20 | -72.9233 | 17.8346 | air |  |
| 21 | -35.7443 | 1.5526 | 1.48749 / 70.24 | element 13 |
| 22 | -499.7198 | 23.9112 | air |  |
| 23 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 24 | infinity | 1.0152 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 96.69 | mm | 0.387 | printed | TABLE-US-00022 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 27.04 | mm | 0.108 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
