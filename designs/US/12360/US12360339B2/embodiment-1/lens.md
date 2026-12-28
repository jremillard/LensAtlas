# Wide-angle lens, 9 elements, 18.2 mm, f/2.9

- lens: US12360339B2/embodiment-1
- source: US12360339B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.2
- f_number: 2.9
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus having the same". It has 9 elements and 2 aspheric surfaces. The focal length is 18.2 mm
at f/2.9, with a half field of 45 degrees.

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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.307 | 1.2 | 1.60311 / 60.6 | element 1 |
| 2 | 9.978 | 4.26 | air |  |
| 3 | 30.342 | 1 | 1.48749 / 70.2 | element 2 |
| 4 | 12.124 | 3.17 | air |  |
| 5 | 28.492 | 2.01 | 1.83481 / 42.7 | element 3 |
| 6 | -662.034 | 5.01 | air |  |
| 7 | infinity | 1.8 | air | stop |
| 8 | 47.613 | 5.77 | 1.816 / 46.6 | element 4 |
| 9 | -8.98 | 0.91 | 1.90366 / 31.3 | element 5 |
| 10 | -16.902 | 5.69 | air |  |
| 11 | -18.534 | 0.92 | 1.69895 / 30.1 | element 6 |
| 12 | 29.517 | 4.4 | 1.59282 / 68.6 | element 7 |
| 13 | -35.692 | 1.1 | air |  |
| 14 | -54.759 | 2.1 | 1.5311 / 55.9 | element 8, asphere |
| 15 | -34.782 | 6.57 | air | asphere |
| 16 | -161.374 | 4.59 | 1.60311 / 60.6 | element 9 |
| 17 | -34.257 | 12.94 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | 4.57136E-05 | -1.97209E-06 | 3.74538E-08 | -4.12263E-10 | 1.59769E-12 |
| 15 | 0 | 1.03365E-04 | -1.108E-06 | 1.95771E-08 | -1.88559E-10 | 6.52817E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.2 | mm | 0.0728 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 12.94 | mm | 0.0518 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.0 deg | 18.2 | mm | 0.364 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 15.9818): the printed height is that without distortion.
