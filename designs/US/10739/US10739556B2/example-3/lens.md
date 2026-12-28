# Telephoto lens, 15 elements, 242.475 mm, f/4.12

- lens: US10739556B2/example-3
- source: US10739556B2
- example: Example 3, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 242.475
- f_number: 4.12
- half_field_deg: 6.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 15 elements with spherical surfaces only. The focal length is 242.475 mm at f/4.12, with a half
field of 6.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 240.83579 | 5.856 | 1.48749 / 70.24 | element 1 |
| 2 | -438.6026 | 0.24 | air |  |
| 3 | 72.43191 | 10.738 | 1.497 / 81.54 | element 2 |
| 4 | -438.58802 | 2.172 | 1.66687 / 58.16 | element 3 |
| 5 | 104.01262 | 0.289 | air |  |
| 6 | 50.3697 | 4.283 | 1.51742 / 52.43 | element 4 |
| 7 | 34.88005 | 9.594 | 1.497 / 81.54 | element 5 |
| 8 | 78.78298 | 6.939 | air |  |
| 9 | 53.17916 | 3.526 | 2.00069 / 25.46 | element 6 |
| 10 | 77.81585 | 2.05 | 1.834 / 37.34 | element 7 |
| 11 | 35.11509 | 16.665 | air |  |
| 12 | 44.92113 | 1.144 | 1.58144 / 40.75 | element 8 |
| 13 | 28.72721 | 7.67 | 1.497 / 81.54 | element 9 |
| 14 | 356.04089 | 10.167 | air |  |
| 15 | infinity | 5.412 | air | stop |
| 16 | -438.63193 | 1.089 | 1.91082 / 35.25 | element 10 |
| 17 | 41.77814 | 2.615 | air |  |
| 18 | -88.58014 | 1.793 | 1.64 / 60.08 | element 11 |
| 19 | 30.42554 | 4.002 | 1.80518 / 25.42 | element 12 |
| 20 | 189.70353 | 1.253 | air |  |
| 21 | 83.37183 | 0.961 | 1.89286 / 20.36 | element 13 |
| 22 | 39.60945 | 9.682 | 1.67003 / 47.23 | element 14 |
| 23 | -94.19744 | 25.624 | air |  |
| 24 | 136.55297 | 3.58 | 1.65818 / 32.99 | element 15 |
| 25 | -1554.5869 | 83.028 | air |  |
| 26 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.004 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 242.475 | mm | 0.97 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 85.141 | mm | 0.341 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
