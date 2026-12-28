# Wide-angle lens, 18 elements, 14.35 mm, f/2.89

- lens: US7649699B2/embodiment-5
- source: US7649699B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.35
- f_number: 2.89
- half_field_deg: 56.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Cemented lens and optical system having
the same". It has 18 elements and one aspheric surface. The focal length is 14.35 mm at f/2.89, with
a half field of 56.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.598 | 3 | 1.78 / 50 | element 1 |
| 2 | 31.238 | 12.29 | air |  |
| 3 | 63.674 | 7.47 | 1.6406 / 58.4 | element 2, asphere |
| 4 | 68.032 | 0.8 | 1.7127 / 13.8 | element 3 |
| 5 | 79.476 | 0.05 | 1.6959 / 17.7 | element 4 |
| 6 | 68.33 | 0.15 | air |  |
| 7 | 39.761 | 1.8 | 1.78 / 50 | element 5 |
| 8 | 16.943 | 7.75 | air |  |
| 9 | 70.105 | 1.8 | 1.78 / 50 | element 6 |
| 10 | 18.934 | 9.57 | air |  |
| 11 | 43.123 | 2 | 1.8294 / 45 | element 7 |
| 12 | 15.497 | 7 | 1.7549 / 26 | element 8 |
| 13 | -225.113 | 2.65 | air |  |
| 14 | 105.224 | 9.81 | 1.4892 / 70.2 | element 9 |
| 15 | -13.547 | 1.2 | 1.85 / 23 | element 10 |
| 16 | -17.952 | 4.55 | air |  |
| 17 | -21.783 | 1.2 | 1.885 / 41 | element 11 |
| 18 | -44.163 | 1 | air |  |
| 19 | infinity | 1 | air | stop |
| 20 | 25.752 | 8.64 | 1.6062 / 40.5 | element 12 |
| 21 | 423.392 | 1.26 | 1.923 / 20.8 | element 13 |
| 22 | 34.571 | 0.98 | air |  |
| 23 | -354.07 | 1.2 | 1.8821 / 38.6 | element 14 |
| 24 | 20.618 | 0.64 | 1.6355 / 22.7 | element 15 |
| 25 | 33.76 | 0.05 | 1.5425 / 29 | element 16 |
| 26 | 27.565 | 3.81 | 1.487 / 70.4 | element 17 |
| 27 | -23.397 | 0.2 | air |  |
| 28 | 53.779 | 4.67 | 1.6532 / 57.4 | element 18 |
| 29 | -33.909 | 38.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.9984E-06 | 1.1075E-09 | -4.1259E-12 | 8.5543E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.35 | mm | 0.0574 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 56.4 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 38.48 | mm | 0.154 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, back focus, number of surfaces.
- **Doubtful value** `ih` (calculated 20.9375): printed image height 21.60; the traced real chief
  ray gives 20.94 at 56.4 degrees (distortion or rounding of the field angle).
