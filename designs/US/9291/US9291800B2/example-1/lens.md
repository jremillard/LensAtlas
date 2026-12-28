# Wide-angle lens, 7 elements, 2.9 mm, f/1.85

- lens: US9291800B2/example-1
- source: US9291800B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 1.85
- half_field_deg: 48.98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and image pickup
apparatus including the same". It has 7 elements and 2 aspheric surfaces. The focal length is 2.9 mm
at f/1.85, with a half field of 48.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.506 | 0.8 | 1.804 / 46.6 | element 1 |
| 2 | 4.605 | 1.06 | air |  |
| 3 | 5.351 | 0.8 | 1.58313 / 59.4 | element 2, asphere |
| 4 | 2.411 | 5.32 | air | asphere |
| 5 | 44.521 | 1.72 | 2.00069 / 25.5 | element 3 |
| 6 | -11.719 | 2.47 | air |  |
| 7 | infinity | 1.87 | air | stop |
| 8 | 23.066 | 0.8 | 1.95906 / 17.5 | element 4 |
| 9 | 5.578 | 3.43 | 1.55332 / 71.7 | element 5 |
| 10 | -8.933 | 0.15 | air |  |
| 11 | 20.695 | 1.63 | 1.497 / 81.5 | element 6 |
| 12 | -30.189 | 0.09 | air |  |
| 13 | 9.814 | 1.89 | 1.7725 / 49.6 | element 7 |
| 14 | 184.683 | 3.99 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1.04978 | 1.81276E-03 | -2.22766E-04 | 1.40361E-05 | -5.52816E-07 | 1.00402E-08 |
| 4 | -0.951025 | 5.11349E-03 | -4.40018E-04 | 3.54637E-05 | -3.15904E-06 | 1.08491E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.82 | mm | 0.0193 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 48.98 deg | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
