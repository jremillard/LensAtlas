# Wide-angle lens, 9 elements, 14.28 mm, f/2.91

- lens: US12360339B2/embodiment-2
- source: US12360339B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.28
- f_number: 2.91
- half_field_deg: 51.88
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus having the same". It has 9 elements and 2 aspheric surfaces. The focal length is 14.28 mm
at f/2.91, with a half field of 51.88 degrees.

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
- Half field: 51.88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.173 | 1.2 | 1.59522 / 67.7 | element 1 |
| 2 | 9.96 | 4.83 | air |  |
| 3 | 22.509 | 1 | 1.497 / 81.5 | element 2 |
| 4 | 7.529 | 1.81 | air |  |
| 5 | 57.731 | 1.65 | 1.9165 / 31.6 | element 3 |
| 6 | -98.374 | 3.25 | air |  |
| 7 | infinity | 1.8 | air | stop |
| 8 | 64.342 | 6.53 | 1.883 / 40.8 | element 4 |
| 9 | -7.326 | 0.91 | 2.00069 / 25.5 | element 5 |
| 10 | -12.387 | 3.52 | air |  |
| 11 | -19.745 | 0.92 | 1.69895 / 30.1 | element 6 |
| 12 | 23.747 | 5.1 | 1.497 / 81.5 | element 7 |
| 13 | -27.013 | 1.44 | air |  |
| 14 | -29.866 | 2.1 | 1.5311 / 55.9 | element 8, asphere |
| 15 | -17.802 | 6.34 | air | asphere |
| 16 | -62.773 | 4.14 | 1.64 / 60.1 | element 9 |
| 17 | -26.587 | 10.97 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 14 | 0 | -2.738441E-05 | -3.88135E-07 | 2.67267E-08 | -4.37155E-10 | 2.30061E-12 | -5.75662E-15 |
| 15 | 0 | 7.95764E-05 | -3.58079E-07 | 2.89945E-08 | -3.41257E-10 | 1.23584E-12 | -2.30241E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.28 | mm | 0.0571 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 10.97 | mm | 0.0439 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 51.88 deg | 18.2 | mm | 0.364 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants, aspheric terms.
- **Doubtful value** `ih` (calculated 15.3332): the printed height is that without distortion.
