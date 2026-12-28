# Camera lens, 9 elements, 41.92 mm, f/1.85

- lens: US11378787B2/example-2
- source: US11378787B2
- example: Numerical Example 2, TABLE-US-00006 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 41.92
- f_number: 1.85
- half_field_deg: 27.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and camera system". It has 9
elements and 2 aspheric surfaces. The focal length is 41.92 mm at f/1.85, with a half field of 27.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -96.518 | 4 | 1.85896 / 22.7 | element 1 |
| 2 | 115.425 | 0.26 | air | asphere |
| 3 | 104.134 | 3.35 | 1.48749 / 70.2 | element 2 |
| 4 | 20.842 | 7.1 | 1.8061 / 40.9 | element 3 |
| 5 | -51.757 | 1.91 | air |  |
| 6 | infinity | 9.47 | air | stop |
| 7 | -31.785 | 2.96 | 1.53775 / 74.7 | element 4 |
| 8 | -13.58 | 2.96 | 1.69895 / 30.1 | element 5 |
| 9 | 139.915 | 2 | air |  |
| 10 | -135.726 | 1.79 | 1.883 / 40.8 | element 6 |
| 11 | -37.333 | 0.36 | air |  |
| 12 | -399.907 | 2.33 | 1.883 / 40.8 | element 7 |
| 13 | -39.544 | 0.87 | air |  |
| 14 | -659.641 | 3.12 | 2.0033 / 28.3 | element 8 |
| 15 | -89.073 | 12.05 | air |  |
| 16 | -35.181 | 3 | 1.71736 / 29.5 | element 9, asphere |
| 17 | -579.717 | 13.97 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.11348E-05 | -6.54297E-09 | 1.45473E-10 | -3.78548E-13 | 6.79599E-16 |
| 16 | 0 | -4.25646E-06 | 7.76315E-08 | -4.15916E-10 | 1.07574E-12 | -1.00091E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.92 | mm | 0.168 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.97 | mm | 0.0559 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.3 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 21.0167): the printed height is that without distortion.
