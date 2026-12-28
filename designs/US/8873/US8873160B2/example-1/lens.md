# Telephoto lens, 13 elements, 72.23 mm, f/2.88

- lens: US8873160B2/example-1
- source: US8873160B2
- example: Example 1, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.23
- f_number: 2.88
- half_field_deg: 8.62
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Imaging Corp. from the patent "Taking lens system and image pickup
apparatus using the same". It has 13 elements with spherical surfaces only. The focal length is
72.23 mm at f/2.88, with a half field of 8.62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.615 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 221.925 | 4.5 | 1.65262 / 40.21 | element 1 |
| 2 | -56.848 | 0.1 | air |  |
| 3 | 57.542 | 3.59 | 1.64755 / 57.96 | element 2 |
| 4 | -418.348 | 1.3 | air |  |
| 5 | -60.491 | 1.6 | 1.84624 / 23.79 | element 3 |
| 6 | 356.42 | 0.1 | air |  |
| 7 | 32.467 | 4.06 | 1.49184 / 69.73 | element 4 |
| 8 | -230.963 | 4.95 | air |  |
| 9 | -125.899 | 1.2 | 1.70704 / 55.47 | element 5 |
| 10 | 20.165 | 3.02 | air |  |
| 11 | -50.372 | 1.2 | 1.65856 / 32 | element 6 |
| 12 | 18.484 | 3.07 | 1.8419 / 25.4 | element 7 |
| 13 | -99.983 | 12.44 | air |  |
| 14 | infinity | 8 | air | stop |
| 15 | 84.248 | 2.96 | 1.59429 / 60.87 | element 8 |
| 16 | -35.357 | 0.1 | air |  |
| 17 | 35.942 | 4 | 1.66755 / 57.05 | element 9 |
| 18 | -22.599 | 1.2 | 1.84666 / 23.78 | element 10 |
| 19 | -263.159 | 0.14 | air |  |
| 20 | 112.142 | 1.2 | 1.72763 / 54.75 | element 11 |
| 21 | 18.598 | 19.57 | air |  |
| 22 | -25 | 1.2 | 1.48826 / 70.17 | element 12 |
| 23 | 40 | 4.5 | 1.87378 / 34.67 | element 13 |
| 24 | -36.507 | 16.58 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.23 | mm | 0.289 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.579 | mm | 0.0663 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 8.615 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
