# Camera lens, 9 elements, 1.951 mm, f/2.5

- lens: US9285567B2/example-2
- source: US9285567B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.951
- f_number: 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements with spherical surfaces only. The focal length is 1.951 mm at f/2.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.87181 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 6.9526 | 3.315 | air |  |
| 3 | 39.06166 | 2 | 1.58913 / 61.14 | element 2 |
| 4 | 3.46891 | 2.541 | air |  |
| 5 | 7.97155 | 0.713 | 1.58913 / 61.14 | element 3 |
| 6 | 2.72836 | 0.9 | air |  |
| 7 | 8.03777 | 2.833 | 1.90366 / 31.32 | element 4 |
| 8 | -8.03777 | 2.26 | 1.58913 / 61.14 | element 5 |
| 9 | -3.95128 | 0.1 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 6.06997 | 2.11 | 1.58913 / 61.14 | element 6 |
| 12 | -2.97518 | 0.6 | 1.84666 / 23.78 | element 7 |
| 13 | 6.066 | 0.302 | air |  |
| 14 | infinity | 2 | 1.71299 / 53.87 | element 8 |
| 15 | -5.50235 | 0.1 | air |  |
| 16 | 9.59296 | 1.9 | 1.7725 / 49.6 | element 9 |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 1 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.628 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.951 | mm | 0.0078 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.616 | mm | 0.0105 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 3.68827). The patent means something else, or the number was misread.
