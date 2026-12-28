# Wide-angle lens, 9 elements, 4.4 mm, f/4

- lens: US11252394B2/embodiment-3
- source: US11252394B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 4
- half_field_deg: 91.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and imaging apparatus
including the same". It has 9 elements and one aspheric surface. The focal length is 4.4 mm at f/4,
with a half field of 91.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 91.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.003 | 1.75 | 2.001 / 29.1 | element 1 |
| 2 | 10.353 | 9.81 | air |  |
| 3 | 27.827 | 0.95 | 2.001 / 29.1 | element 2 |
| 4 | 10.911 | 5.58 | air |  |
| 5 | -14.687 | 1 | 1.9225 / 36 | element 3 |
| 6 | 20.939 | 0.65 | air |  |
| 7 | 29.084 | 2.26 | 1.89286 / 20.4 | element 4 |
| 8 | -16.39 | 3.71 | air |  |
| 9 | infinity | 8.5 | 1.883 / 40.8 |  |
| 10 | infinity | 2.21 | air |  |
| 11 | infinity | 0.6 | air | stop |
| 12 | 571.71 | 1.69 | 1.5231 / 50.8 | element 5 |
| 13 | -20.256 | 2 | air |  |
| 14 | infinity | 8.5 | 1.883 / 40.8 |  |
| 15 | infinity | 1.42 | air |  |
| 16 | -56.169 | 1.71 | 1.43875 / 94.7 | element 6, asphere |
| 17 | -12.502 | 0.98 | air |  |
| 18 | -176.273 | 2.63 | 1.43875 / 94.9 | element 7 |
| 19 | -13.451 | 0.5 | air |  |
| 20 | -31.094 | 1.2 | 2.0054 / 27.7 | element 8 |
| 21 | 26.939 | 0.5 | air |  |
| 22 | 25.291 | 4.73 | 1.43875 / 94.9 | element 9 |
| 23 | -9.963 | 20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | -3.70913E-04 | -1.4562E-08 | -7.58114E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 20 | mm | 0.08 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 7 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
