# Zoom lens, 8 elements, 4.63 to 34.92 mm, f/3.85 to 6.73

- lens: US10156707B2/example-6
- source: US10156707B2
- example: Example 6, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 34.92
- f_number: 3.85 to 6.73
- half_field_deg: 42.54 to 6.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 8 elements and 7 aspheric surfaces. The focal length is 4.63 to
34.92 mm at f/3.85 to 6.73, with a half field of 42.54 to 6.79 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 3.85 | 42.54 | 0.399 | 9.9 | 5 | 3.109 |
| 2 | 12.5 | 5.92 | 18.765 | 3.659 | 3.596 | 10.68 | 4.791 |
| 3 | 34.92 | 6.73 | 6.785 | 12.02 | 0.491 | 13.65 | 4.557 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.3242 | 0.4 | 1.8467 / 23.8 | element 1 |
| 2 | 10.6 | 2.3 | 1.6226 / 58.19 | element 2 |
| 3 | -460.2854 | d3 | air | asphere |
| 4 | -80 | 0.3 | 1.8348 / 42.73 | element 3 |
| 5 | 4.6243 | 1.9 | air |  |
| 6 | -45 | 0.6 | 1.5311 / 55.9 | element 4, asphere |
| 7 | 9.1 | 0.2 | air | asphere |
| 8 | 8.0835 | 1 | 1.946 / 17.98 | element 5 |
| 9 | 19 | d9 | air |  |
| 10 | infinity | 0.2 | air | stop |
| 11 | 3.5396 | 1.8 | 1.5891 / 61.24 | element 6, asphere |
| 12 | -11.1147 | 0.3 | air | asphere |
| 13 | -48.5 | 1.1 | 1.6355 / 23.89 | element 7 |
| 14 | 5.4114 | d14 | air | asphere |
| 15 | 20.5 | 1.4 | 1.5311 / 55.9 | element 8, asphere |
| 16 | -43 | d16 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 18 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.57E-05 | -8.08E-09 | 0 |
| 6 | 0 | -1.37E-03 | -3.37E-05 | 6.99E-06 |
| 7 | 0 | -1.74E-03 | 7.85E-06 | 5.39E-06 |
| 11 | 0 | -6.93E-04 | 0 | 0 |
| 12 | 0 | 8.4E-04 | 1.58E-04 | 0 |
| 14 | 0 | 5.99E-03 | 3.98E-04 | 8.84E-05 |
| 15 | 0 | 2E-04 | 8.51E-06 | -1.43E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.54 deg, position 1 | 3.35 | mm | 0.067 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 12.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.765 deg, position 2 | 4.05 | mm | 0.081 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 34.92 | mm | 0.14 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.785 deg, position 3 | 4.05 | mm | 0.081 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
