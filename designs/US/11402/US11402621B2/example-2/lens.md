# Camera lens, 8 elements, 1 mm, f/5.03

- lens: US11402621B2/example-2
- source: US11402621B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.03
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Objective lens for endoscope and endoscope".
It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/5.03, with a half
field of 36.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 25 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.247 | 1.768 / 71.7 |  |
| 2 | infinity | 0.1976 | air |  |
| 3 | 2.7169 | 0.2964 | 2.0509 / 26.94 | element 1 |
| 4 | 1.2053 | 0.3557 | air |  |
| 5 | -99.9066 | 0.2964 | 2.001 / 29.13 | element 2 |
| 6 | 2.0945 | 0.1482 | air |  |
| 7 | -99.9066 | 1.1954 | 2.001 / 29.13 | element 3 |
| 8 | -1.2883 | 1.1954 | 1.58144 / 40.75 | element 4 |
| 9 | -4.8143 | 0.988 | air |  |
| 10 | infinity | 0.0346 | air | stop |
| 11 | infinity | 2.0056 | 1.51633 / 64.05 | element 5 |
| 12 | -1.641 | 1.0373 | 1.92286 / 20.88 | element 6 |
| 13 | -1.8781 | 0.0988 | air |  |
| 14 | 2.4136 | 0.8003 | 1.5168 / 69.89 | element 7 |
| 15 | -1.641 | 0.4742 | 1.92286 / 20.88 | element 8 |
| 16 | -7.7416 | 0.4564 | air |  |
| 17 | infinity | 2.4205 | 1.5592 / 53.92 |  |
| 18 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.97 | mm | 0.00788 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- Object 25 in front of the cover glass, the distance stated for the Table 3 data; the image lies on
  the back face of the last plate (printed distance 0.0000).
- **Doubtful value** `bf` (calculated 1.98401): the table's radii and spacings give 1.984 against
  the printed 1.97 (f computes to 1.006 against 1.00).
