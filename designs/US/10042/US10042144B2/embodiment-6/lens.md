# Wide-angle lens, 9 elements, 10.3 mm, f/2.88

- lens: US10042144B2/embodiment-6
- source: US10042144B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.3
- f_number: 2.88
- half_field_deg: 64.55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Image pickup apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 10.3 mm at f/2.88, with a half field of 64.55
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 64.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.416 | 2.35 | 1.58313 / 59.4 | element 1 |
| 2 | 14.047 | 12.56 | air | asphere |
| 3 | 67.65 | 2.35 | 1.59522 / 67.7 | element 2 |
| 4 | 14.208 | 8.09 | air |  |
| 5 | 18.52 | 5.05 | 2.00069 / 25.5 | element 3 |
| 6 | 28.878 | 10.48 | air |  |
| 7 | 15.666 | 4.2 | 1.73077 / 40.5 | element 4, asphere |
| 8 | -184.044 | 1.25 | 1.92286 / 18.9 | element 5 |
| 9 | 23.221 | 2 | air |  |
| 10 | -213.499 | 2.5 | 1.48749 / 70.2 | element 6 |
| 11 | -24.009 | 1.65 | air |  |
| 12 | infinity | 0.55 | air | stop |
| 13 | 22.907 | 1.65 | 1.55332 / 71.7 | element 7 |
| 14 | -79.667 | 8.89 | air | asphere |
| 15 | -57.566 | 1.95 | 1.497 / 81.5 | element 8 |
| 16 | -23.283 | 1.34 | air |  |
| 17 | -46.878 | 1.65 | 1.73077 / 40.5 | element 9, asphere |
| 18 | -132.459 | 7.57 | air |  |
| 19 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.05763 | 1.96033E-05 | -3.54949E-08 | 1.76153E-10 | -2.66654E-13 |
| 7 | 0 | -4.77795E-05 | -4.38578E-08 | -7.30949E-09 | 7.79123E-11 |
| 14 | 0 | 2.78219E-06 | -1.68836E-07 | 0 | 0 |
| 17 | 5.18925 | -1.16909E-04 | -3.75379E-07 | 2.4255E-09 | -3.45395E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 9.69 | mm | 0.0388 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 64.55 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 18.5096): the printed height is that without distortion.
