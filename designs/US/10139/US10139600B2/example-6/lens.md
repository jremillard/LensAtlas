# Camera lens, 14 elements, 108.53 mm, f/2.06

- lens: US10139600B2/example-6
- source: US10139600B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 108.53
- f_number: 2.06
- half_field_deg: 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements with spherical surfaces only. The focal length is 108.53 mm at f/2.06, with a half field
of 14.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.9707 | 4.6072 | 1.91082 / 35.25 | element 1 |
| 2 | 265.6927 | 0.1 | air |  |
| 3 | 86.9451 | 5.9801 | 1.497 / 81.61 | element 2 |
| 4 | -874.2744 | 0.5169 | air |  |
| 5 | infinity | 1.8503 | 1.51742 / 52.43 | element 3 |
| 6 | 65.0251 | 4.5996 | 1.883 / 39.22 | element 4 |
| 7 | 158.2965 | 1.7996 | air |  |
| 8 | infinity | 1.7714 | 1.6398 / 34.49 | element 5 |
| 9 | 31.9636 | 10.3262 | 1.55032 / 75.5 | element 6 |
| 10 | infinity | 5.4736 | air |  |
| 11 | infinity | 4.3959 | air | stop |
| 12 | 2965.9301 | 3.5984 | 1.86631 / 21.68 | element 7 |
| 13 | -65.0753 | 1.5185 | 1.883 / 39.22 | element 8 |
| 14 | 52.652 | 19.5212 | air |  |
| 15 | -270.6026 | 3.8493 | 1.55032 / 75.5 | element 9 |
| 16 | -56.5189 | 1.6333 | 1.68893 / 31.16 | element 10 |
| 17 | -114.5219 | 0.1 | air |  |
| 18 | 47.3377 | 10.4058 | 1.59282 / 68.62 | element 11 |
| 19 | -83.0299 | 1.8404 | 1.76182 / 26.61 | element 12 |
| 20 | 83.0299 | 9.5033 | air |  |
| 21 | 111.7491 | 6.8612 | 2.001 / 29.13 | element 13 |
| 22 | -104.9887 | 18.8425 | air |  |
| 23 | -37.9292 | 1.5636 | 1.5168 / 64.2 | element 14 |
| 24 | -576.1539 | 20.7531 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.0274 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 108.53 | mm | 0.434 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 23.89 | mm | 0.0956 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
