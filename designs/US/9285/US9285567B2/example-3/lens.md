# Camera lens, 8 elements, 2.022 mm, f/2.5

- lens: US9285567B2/example-3
- source: US9285567B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.022
- f_number: 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements with spherical surfaces only. The focal length is 2.022 mm at f/2.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.6095 | 1.888 | 1.7725 / 49.6 | element 1 |
| 2 | 4.9526 | 3.027 | air |  |
| 3 | infinity | 0.8 | 1.618 / 63.33 | element 2 |
| 4 | 3.267 | 3.305 | air |  |
| 5 | 15.97196 | 3.004 | 1.84666 / 23.78 | element 3 |
| 6 | -15.97196 | 3 | 1.801 / 34.97 | element 4 |
| 7 | -6.54736 | 0.1 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 4.13306 | 2.11 | 1.497 / 81.54 | element 5 |
| 10 | -4.13306 | 0.6 | 1.84666 / 23.78 | element 6 |
| 11 | 5.34233 | 0.242 | air |  |
| 12 | 43.66346 | 2 | 1.6223 / 53.17 | element 7 |
| 13 | -5.1416 | 0.1 | air |  |
| 14 | 8.33153 | 2.5 | 1.72916 / 54.68 | element 8 |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 19 | infinity | 1.022 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.022 | mm | 0.00809 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.011 | mm | 0.012 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 4.45489). The patent means something else, or the number was misread.
