# Wide-angle lens, 11 elements, 1.5 mm, f/2.8

- lens: US10197779B2/embodiment-4
- source: US10197779B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.5
- f_number: 2.8
- half_field_deg: 93.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 11 elements and 6 aspheric surfaces. The focal length is 1.5
mm at f/2.8, with a half field of 93.2 degrees.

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
- Half field: 93.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.469 | 1.2 | 1.83481 / 42.7 | element 1 |
| 2 | 9.786 | 5.68 | air |  |
| 3 | 24.865 | 0.7 | 1.88202 / 37.2 | element 2, asphere |
| 4 | 7.378 | 4.35 | air | asphere |
| 5 | 80.368 | 0.5 | 1.804 / 46.6 | element 3 |
| 6 | 11.041 | 6.9 | air |  |
| 7 | -27.683 | 0.45 | 1.713 / 53.9 | element 4 |
| 8 | 13.14 | 0.63 | air |  |
| 9 | 16.036 | 0.45 | 1.95906 / 17.5 | element 5 |
| 10 | 9.928 | 3.91 | 2.00069 / 25.5 | element 6 |
| 11 | -16.6 | 10.8 | air |  |
| 12 | infinity | 0.47 | air | stop |
| 13 | 20.01 | 1.14 | 1.4971 / 81.6 | element 7, asphere |
| 14 | -20.005 | 0.5 | air | asphere |
| 15 | -14.518 | 1.06 | 1.48749 / 70.2 | element 8 |
| 16 | -4.427 | 0.45 | 2.001 / 29.1 | element 9 |
| 17 | 85.011 | 0.55 | air |  |
| 18 | 14.918 | 2.34 | 1.497 / 81.5 | element 10 |
| 19 | -75.49 | 0.59 | air |  |
| 20 | 14.013 | 2.34 | 1.55332 / 71.7 | element 11, asphere |
| 21 | -4.798 | 9.98 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.926595 | 1.74251E-04 | -9.19603E-08 | -6.18843E-09 | 0 |
| 4 | -1.55179 | 3.15057E-04 | 6.87929E-06 | 0 | 0 |
| 13 | 1.1674 | 1.89852E-04 | 4.3652E-04 | -2.12647E-05 | 8.21093E-07 |
| 14 | -2.35943 | 6.47874E-04 | 5.69574E-04 | 0 | 0 |
| 20 | -1.60281 | -1.12845E-03 | 6.14929E-06 | 8.93187E-07 | -4.26931E-08 |
| 21 | -1.8397 | -1.11349E-03 | -9.48115E-06 | 2.37243E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 9.98 | mm | 0.0399 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 3.15 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
