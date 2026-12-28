# Camera lens, 13 elements, 112.52 mm, f/2.06

- lens: US10274704B2/example-5
- source: US10274704B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 112.52
- f_number: 2.06
- half_field_deg: 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements with spherical surfaces only. The focal length is 112.52 mm at f/2.06, with a half field
of 14.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.9591 | 3.7479 | 1.902 / 25.26 | element 1 |
| 2 | 760.5207 | 0.0964 | air |  |
| 3 | 61.8323 | 8.6559 | 1.59522 / 67.73 | element 2 |
| 4 | -361.3655 | 1.9419 | 1.66998 / 39.27 | element 3 |
| 5 | 63.4768 | 4.2987 | 1.883 / 40.76 | element 4 |
| 6 | 150.7495 | 1.1994 | air |  |
| 7 | 245.7159 | 1.7872 | 1.6668 / 33.05 | element 5 |
| 8 | 35.2319 | 9.0394 | 1.53775 / 74.7 | element 6 |
| 9 | 579.1724 | 8.6944 | air |  |
| 10 | infinity | 4.3466 | air | stop |
| 11 | -248.4832 | 3.0912 | 1.95906 / 17.47 | element 7 |
| 12 | -68.2 | 1.314 | 1.79952 / 42.22 | element 8 |
| 13 | 50.5647 | 19.9748 | air |  |
| 14 | 636.5031 | 3.8644 | 1.53775 / 74.7 | element 9 |
| 15 | -77.7425 | 0.048 | air |  |
| 16 | 68.9992 | 9.0855 | 1.618 / 63.33 | element 10 |
| 17 | -41.8764 | 2.415 | 1.78472 / 25.68 | element 11 |
| 18 | 102.7659 | 12.4147 | air |  |
| 19 | 145.6695 | 7.4869 | 2.001 / 29.13 | element 12 |
| 20 | -70.9468 | 9.6024 | air |  |
| 21 | -54.342 | 1.4004 | 1.51633 / 64.06 | element 13 |
| 22 | 82.3881 | 28.0562 | air |  |
| 23 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 24 | infinity | 1.0158 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 112.52 | mm | 0.45 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 31.18 | mm | 0.125 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
