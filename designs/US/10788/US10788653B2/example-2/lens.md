# Telephoto lens, 11 elements, 48.503 mm, f/2.86

- lens: US10788653B2/example-2
- source: US10788653B2
- example: Example 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.503
- f_number: 2.86
- half_field_deg: 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 48.503 mm at f/2.86, with a half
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
| 1 | 25.47686 | 4.092 | 1.72551 / 55.22 | element 1 |
| 2 | 261.86195 | 0.2 | air |  |
| 3 | 19.99278 | 2.292 | 1.84399 / 23.12 | element 2 |
| 4 | 27.90409 | 1.045 | 1.54686 / 53.35 | element 3 |
| 5 | 11.34321 | 5.271 | air |  |
| 6 | infinity | 5.827 | air | stop |
| 7 | -13.79559 | 1.317 | 1.82324 / 23.84 | element 4 |
| 8 | 42.11701 | 5.017 | 1.497 / 81.54 | element 5 |
| 9 | -22.86594 | 2.875 | air |  |
| 10 | -74.51508 | 2.908 | 1.82996 / 44.51 | element 6 |
| 11 | -23.92404 | 0.2 | air |  |
| 12 | 170.0904 | 2.257 | 1.76358 / 51.64 | element 7 |
| 13 | -81.78636 | 0.2 | air |  |
| 14 | 41.09769 | 3.049 | 1.74595 / 53.41 | element 8 |
| 15 | -103.05031 | 1.675 | air |  |
| 16 | 69.71212 | 1 | 1.85001 / 37.48 | element 9 |
| 17 | 13.28087 | 4.388 | air |  |
| 18 | 103.15745 | 2.702 | 1.85001 / 22.5 | element 10 |
| 19 | -83.40264 | 10.041 | air |  |
| 20 | -20.56924 | 6 | 1.83313 / 44.69 | element 11 |
| 21 | -16.89828 | 10 | air |  |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | 7.047 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.503 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 17.706 | mm | 0.0708 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
