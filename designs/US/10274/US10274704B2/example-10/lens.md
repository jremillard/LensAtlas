# Camera lens, 14 elements, 106.71 mm, f/2.06

- lens: US10274704B2/example-10
- source: US10274704B2
- example: Example 10, TABLE-US-00028 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 106.71
- f_number: 2.06
- half_field_deg: 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements with spherical surfaces only. The focal length is 106.71 mm at f/2.06, with a half field
of 15.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.5998 | 3.9096 | 1.95375 / 32.32 | element 1 |
| 2 | 265.6927 | 0.1 | air |  |
| 3 | 112.611 | 5.1274 | 1.603 / 65.44 | element 2 |
| 4 | -630.208 | 0.3656 | air |  |
| 5 | infinity | 1.7122 | 1.56732 / 42.82 | element 3 |
| 6 | 51.4992 | 5.5274 | 1.883 / 39.22 | element 4 |
| 7 | 162.4926 | 1.753 | air |  |
| 8 | infinity | 1.7714 | 1.6398 / 34.49 | element 5 |
| 9 | 28.3591 | 11.0504 | 1.603 / 65.44 | element 6 |
| 10 | infinity | 6.0649 | air |  |
| 11 | infinity | 4.9771 | air | stop |
| 12 | -268.9987 | 3.434 | 1.95906 / 17.47 | element 7 |
| 13 | -57.8574 | 1.2286 | 1.8515 / 40.78 | element 8 |
| 14 | 52.2808 | 18.5116 | air |  |
| 15 | -266.3385 | 4.7808 | 1.55032 / 75.5 | element 9 |
| 16 | -39.7875 | 1.5316 | 1.68893 / 31.16 | element 10 |
| 17 | -103.6836 | 0.1 | air |  |
| 18 | 44.3141 | 10.4064 | 1.59282 / 68.62 | element 11 |
| 19 | -76.6672 | 1.84 | 1.76182 / 26.61 | element 12 |
| 20 | 76.6672 | 9.7185 | air |  |
| 21 | 106.0692 | 6.0244 | 2.001 / 29.13 | element 13 |
| 22 | -108.3094 | 19.9063 | air |  |
| 23 | -34.7316 | 1.5636 | 1.5168 / 64.2 | element 14 |
| 24 | -114.9974 | 23.8507 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.0201 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 106.71 | mm | 0.427 | printed | TABLE-US-00028 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 26.98 | mm | 0.108 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
