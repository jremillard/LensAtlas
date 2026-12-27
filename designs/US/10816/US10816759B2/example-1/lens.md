# Camera lens, 6 elements, 5.03 mm, f/1.8

- lens: US10816759B2/example-1
- source: US10816759B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.03
- f_number: 1.8
- half_field_deg: 33.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent "Imaging lens and
optical apparatus". It has 6 elements with spherical surfaces only. The focal length is 5.03 mm at
f/1.8, with a half field of 33.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.4995 | 0.8 | 1.651 / 56.24 | element 1 |
| 2 | 3.6028 | 2.4528 | air |  |
| 3 | -76.9928 | 1.9551 | 1.83481 / 42.72 | element 2 |
| 4 | -13.1166 | 0.15 | air |  |
| 5 | 5.4057 | 3 | 2.001 / 29.13 | element 3 |
| 6 | -13.9521 | 0.2 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | -9.2839 | 0.6 | 2.1042 / 17.02 | element 4 |
| 9 | 4.8094 | 0.42 | air |  |
| 10 | infinity | 2.2 | 1.883 / 40.76 | element 5 |
| 11 | -6.234 | 0.15 | air |  |
| 12 | 7.6932 | 2.2102 | 1.6993 / 51.11 | element 6 |
| 13 | infinity | 3 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.4946 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.03 | mm | 0.0201 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.15 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 5.45453). The patent means something else, or the number was misread.
