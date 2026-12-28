# Wide-angle lens, 11 elements, 6.235 mm, f/1.93

- lens: US11086101B2/example-2
- source: US11086101B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.235
- f_number: 1.93
- half_field_deg: 45.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 6.235 mm at f/1.93, with a half
field of 45.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.00601 | 2.099 | 1.7725 / 49.6 | element 1 |
| 2 | 10.57761 | 2.931 | air |  |
| 3 | 19.51459 | 1.647 | 1.85025 / 30.05 | element 2 |
| 4 | 10.38297 | 2.999 | air |  |
| 5 | 114.17207 | 1.94 | 1.804 / 46.58 | element 3 |
| 6 | 14.94225 | 5.151 | air |  |
| 7 | 20.80895 | 4.798 | 1.72916 / 54.68 | element 4 |
| 8 | -20.80895 | 2 | air |  |
| 9 | 27.54248 | 1.153 | 1.8515 / 40.78 | element 5 |
| 10 | 8.26018 | 3.118 | air |  |
| 11 | 21.41521 | 2.012 | 1.84666 / 23.78 | element 6 |
| 12 | 327.02495 | 3.1 | air |  |
| 13 | infinity | 7.271 | air | stop |
| 14 | 69.62238 | 3.459 | 1.72 / 43.69 | element 7 |
| 15 | -16.39164 | 0.297 | air |  |
| 16 | 23.65244 | 0.9 | 1.58144 / 40.75 | element 8 |
| 17 | 11.48962 | 0.527 | air |  |
| 18 | 16.91028 | 5.445 | 1.618 / 63.33 | element 9 |
| 19 | -9.84137 | 0.9 | 1.89286 / 20.36 | element 10 |
| 20 | -61.61543 | 0.55 | air |  |
| 21 | 1061.10716 | 2.3 | 1.72916 / 54.68 | element 11 |
| 22 | -31.93063 | 5 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.14 |  |
| 24 | infinity | 6.361 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.235 | mm | 0.0249 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
