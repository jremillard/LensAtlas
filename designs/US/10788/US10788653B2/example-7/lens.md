# Telephoto lens, 10 elements, 48.509 mm, f/2.85

- lens: US10788653B2/example-7
- source: US10788653B2
- example: Example 7, TABLE-US-00013 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.509
- f_number: 2.85
- half_field_deg: 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 10 elements with spherical surfaces only. The focal length is 48.509 mm at f/2.85, with a half
field of 10.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.19932 | 5.289 | 1.71833 / 32.38 | element 1 |
| 2 | -1096.63098 | 0.2 | air |  |
| 3 | 20.75365 | 3.808 | 1.59522 / 67.73 | element 2 |
| 4 | 34.84796 | 1.078 | 1.51999 / 64.23 | element 3 |
| 5 | 11.96163 | 5.094 | air |  |
| 6 | infinity | 5.861 | air | stop |
| 7 | -13.46203 | 3.719 | 1.77171 / 27.93 | element 4 |
| 8 | 51.61499 | 6.01 | 1.59522 / 67.73 | element 5 |
| 9 | -17.97847 | 3.024 | air |  |
| 10 | 25135.4067 | 6 | 1.80618 / 47.38 | element 6 |
| 11 | -32.0255 | 0.2 | air |  |
| 12 | 30.89268 | 2.853 | 1.74995 / 53.01 | element 7 |
| 13 | 325.22326 | 2.407 | air |  |
| 14 | 78.6969 | 1 | 1.98929 / 23.17 | element 8 |
| 15 | 15.24617 | 4.344 | air |  |
| 16 | 54.18708 | 6 | 2.00001 / 15 | element 9 |
| 17 | -335.09932 | 8.722 | air |  |
| 18 | -22.57582 | 6 | 1.80853 / 36.27 | element 10 |
| 19 | -18.306 | 10 | air |  |
| 20 | infinity | 1 | 1.5168 / 64.2 |  |
| 21 | infinity | 7.743 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.509 | mm | 0.194 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 18.402 | mm | 0.0736 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
