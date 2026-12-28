# Telephoto lens, 13 elements, 84.2 mm, f/3.5

- lens: US8873160B2/example-9
- source: US8873160B2
- example: Example 9, TABLE-US-00014 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84.2
- f_number: 3.5
- half_field_deg: 7.66
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Imaging Corp. from the patent "Taking lens system and image pickup
apparatus using the same". It has 13 elements with spherical surfaces only. The focal length is 84.2
mm at f/3.5, with a half field of 7.66 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.655 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 736.85 | 4.5 | 1.64231 / 33.31 | element 1 |
| 2 | -49.055 | 0.1 | air |  |
| 3 | 57.047 | 3.59 | 1.62409 / 40.42 | element 2 |
| 4 | -413.948 | 1.3 | air |  |
| 5 | -52.542 | 1.6 | 1.85354 / 25.99 | element 3 |
| 6 | 730.454 | 0.1 | air |  |
| 7 | 24.765 | 4.06 | 1.49199 / 69.72 | element 4 |
| 8 | 112.273 | 6.03 | air |  |
| 9 | 115.684 | 1.2 | 1.71077 / 55.33 | element 5 |
| 10 | 14.935 | 3.02 | air |  |
| 11 | -83.024 | 1.2 | 1.63934 / 41.67 | element 6 |
| 12 | 14.728 | 3.07 | 1.8642 / 40.46 | element 7 |
| 13 | -114.864 | 7.62 | air |  |
| 14 | infinity | 5.05 | air | stop |
| 15 | 66.55 | 2.96 | 1.55027 / 63.99 | element 8 |
| 16 | -56.974 | 0.1 | air |  |
| 17 | 34.901 | 4 | 1.70049 / 55.71 | element 9 |
| 18 | -19.476 | 1.2 | 1.84666 / 23.78 | element 10 |
| 19 | -63.227 | 0.93 | air |  |
| 20 | 60.865 | 1.2 | 1.883 / 40.77 | element 11 |
| 21 | 12.486 | 24.89 | air |  |
| 22 | -25 | 1.2 | 1.48904 / 70.07 | element 12 |
| 23 | 40 | 4.5 | 1.85998 / 28.2 | element 13 |
| 24 | -27.362 | 13.13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.2 | mm | 0.337 | printed | TABLE-US-00014 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.129 | mm | 0.0525 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 7.655 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
