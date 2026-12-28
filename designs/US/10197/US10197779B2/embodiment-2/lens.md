# Wide-angle lens, 9 elements, 2 mm, f/2

- lens: US10197779B2/embodiment-2
- source: US10197779B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: 2
- half_field_deg: 90.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 9 elements and 4 aspheric surfaces. The focal length is 2 mm
at f/2, with a half field of 90.2 degrees.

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
- Half field: 90.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.739 | 1.25 | 1.7725 / 49.6 | element 1 |
| 2 | 11.637 | 3.01 | air |  |
| 3 | 14.589 | 1 | 1.95906 / 17.5 | element 2 |
| 4 | 8.566 | 4.89 | air |  |
| 5 | 8.545 | 1 | 1.76802 / 49.2 | element 3, asphere |
| 6 | 3.33 | 5.07 | air | asphere |
| 7 | -8.737 | 0.6 | 1.59522 / 67.7 | element 4 |
| 8 | 10.806 | 5.67 | 2.00069 / 25.5 | element 5 |
| 9 | -14.548 | 1.87 | air |  |
| 10 | infinity | 1.1 | air | stop |
| 11 | 5.558 | 4.86 | 1.497 / 81.5 | element 6 |
| 12 | -5.56 | 0.54 | air |  |
| 13 | -4.083 | 0.4 | 1.85478 / 24.8 | element 7 |
| 14 | 11.045 | 2.71 | 1.497 / 81.5 | element 8 |
| 15 | -6.148 | 1.24 | air |  |
| 16 | 9.09 | 3.98 | 1.55332 / 71.7 | element 9, asphere |
| 17 | -7.14 | 1.46 | air | asphere |
| 18 | infinity | 1.6 | 1.5163 / 64.1 |  |
| 19 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.337697 | 0 | -6.93664E-05 | 1.99836E-06 | -2.02822E-08 |
| 6 | -1.03997 | 1.46726E-03 | -9.52085E-05 | -1.69641E-06 | 2.26511E-07 |
| 16 | -1.06802 | -7.50562E-04 | 2.07296E-05 | -1.04976E-06 | 1.28819E-08 |
| 17 | -0.665735 | 6.1606E-04 | -1.49996E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.51 | mm | 0.018 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 4 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
