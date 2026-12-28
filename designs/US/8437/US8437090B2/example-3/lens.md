# Zoom lens, 11 elements, 4.4 to 50.75 mm, f/3.58 to 6.09

- lens: US8437090B2/example-3
- source: US8437090B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 50.75
- f_number: 3.58 to 6.09
- half_field_deg: 43.44 to 4.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 3 aspheric surfaces. The focal length is 4.4 to 50.75 mm
at f/3.58 to 6.09, with a half field of 43.44 to 4.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 3.58 | 43.44 | 0.7 | 17.29 | 1 | 1.09 | 7.21 |
| 2 | 14.86 | 5.03 | 14.53 | 12.08 | 4.88 | 2.36 | 2.13 | 12.07 |
| 3 | 50.75 | 6.09 | 4.3 | 27.83 | 1.02 | 4.21 | 9.62 | 8.64 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.718 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 28.35 | 3 | 1.497 / 81.5 | element 2 |
| 3 | 270.615 | 0.1 | air |  |
| 4 | 37.07 | 2 | 1.6968 / 55.5 | element 3 |
| 5 | 198.718 | d5 | air |  |
| 6 | -19399.678 | 1.03 | 1.85135 / 40.1 | element 4 |
| 7 | 5.891 | 2.84 | air | asphere |
| 8 | -35.292 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 19.252 | 0.2 | air |  |
| 10 | 10.873 | 1.4 | 1.94595 / 18 | element 6 |
| 11 | 38.1 | d11 | air |  |
| 12 | 7.535 | 1.4 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -39.703 | 0.92 | air | asphere |
| 14 | infinity | 1.48 | air | stop |
| 15 | 16.098 | 0.6 | 1.94595 / 18 | element 8 |
| 16 | 7.574 | 0.29 | air |  |
| 17 | 29.633 | 1.45 | 1.60311 / 60.6 | element 9 |
| 18 | -9.543 | d18 | air |  |
| 19 | -25.546 | 0.5 | 1.48749 / 70.2 | element 10 |
| 20 | 21.446 | d20 | air |  |
| 21 | 13.911 | 1.6 | 1.6968 / 55.5 | element 11 |
| 22 | 63.769 | d22 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.10287 | 6.93044E-04 | 1.62873E-05 | -3.39845E-07 | 1.85149E-08 |
| 12 | -1.40191 | 6.64943E-05 | 3.39935E-06 | 3.8562E-07 | 2.94359E-08 |
| 13 | -123.906 | -4.48665E-05 | 1.2454E-05 | 6.51078E-08 | 4.76659E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.14 | mm | 0.0326 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.44 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 14.86 | mm | 0.0594 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13 | mm | 0.052 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.53 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 50.75 | mm | 0.203 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.57 | mm | 0.0383 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.3 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
