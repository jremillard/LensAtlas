# Camera lens, 13 elements, 103.03 mm, f/2.06

- lens: US10274704B2/example-9
- source: US10274704B2
- example: Example 9, TABLE-US-00025 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 103.03
- f_number: 2.06
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements with spherical surfaces only. The focal length is 103.03 mm at f/2.06, with a half field
of 16.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.0761 | 6.2864 | 1.95375 / 32.32 | element 1 |
| 2 | 340.6133 | 0.1522 | air |  |
| 3 | 46.8672 | 11.7949 | 1.53775 / 74.7 | element 2 |
| 4 | -747.4351 | 1.3297 | 1.71736 / 29.52 | element 3 |
| 5 | 37.0837 | 3.0563 | air |  |
| 6 | 58.6171 | 4.1803 | 1.59522 / 67.73 | element 4 |
| 7 | 181.3674 | 4.9401 | air |  |
| 8 | -553.7538 | 3.3817 | 1.95906 / 17.47 | element 5 |
| 9 | -89.4862 | 1.378 | 1.8044 / 39.59 | element 6 |
| 10 | 53.2208 | 17.9196 | air |  |
| 11 | infinity | 7.6001 | air | stop |
| 12 | 71.9487 | 6.46 | 1.816 / 46.62 | element 7 |
| 13 | -65.798 | 1.9104 | 1.74077 / 27.79 | element 8 |
| 14 | 32.9278 | 8.2443 | 1.59522 / 67.73 | element 9 |
| 15 | 230.5076 | 8.5168 | air |  |
| 16 | 362.2624 | 2.3568 | 1.673 / 38.15 | element 10 |
| 17 | 47.2777 | 15.2004 | 1.95 / 29.37 | element 11 |
| 18 | -37.7872 | 1.5681 | 1.673 / 38.15 | element 12 |
| 19 | -1146.2603 | 8.74 | air |  |
| 20 | -42.1776 | 1.5201 | 1.76182 / 26.52 | element 13 |
| 21 | -78.1562 | 24.7753 | air |  |
| 22 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 23 | infinity | 1.0175 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 103.03 | mm | 0.412 | printed | TABLE-US-00025 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 27.9 | mm | 0.112 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
