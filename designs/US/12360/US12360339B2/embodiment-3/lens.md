# Wide-angle lens, 9 elements, 16.48 mm, f/2.9

- lens: US12360339B2/embodiment-3
- source: US12360339B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.48
- f_number: 2.9
- half_field_deg: 47.84
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus having the same". It has 9 elements and 2 aspheric surfaces. The focal length is 16.48 mm
at f/2.9, with a half field of 47.84 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.125 | 1.1 | 1.60311 / 60.6 | element 1 |
| 2 | 9.735 | 3.67 | air |  |
| 3 | 30.493 | 1 | 1.48749 / 70.2 | element 2 |
| 4 | 10.586 | 3.21 | air |  |
| 5 | 40.191 | 1.71 | 1.834 / 37.2 | element 3 |
| 6 | -392.36 | 5.43 | air |  |
| 7 | infinity | 1.8 | air | stop |
| 8 | 38.857 | 6.25 | 1.83481 / 42.7 | element 4 |
| 9 | -8.128 | 0.9 | 1.90366 / 31.3 | element 5 |
| 10 | -16.045 | 4.69 | air |  |
| 11 | -16.526 | 0.92 | 1.68893 / 31.1 | element 6 |
| 12 | 19.781 | 5.8 | 1.59282 / 68.6 | element 7 |
| 13 | -26.412 | 0.91 | air |  |
| 14 | -50.009 | 2.1 | 1.5311 / 55.9 | element 8, asphere |
| 15 | -32.615 | 6.74 | air | asphere |
| 16 | -109.118 | 4.42 | 1.62299 / 58.2 | element 9 |
| 17 | -31.658 | 12.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | -1 | 5.22756E-05 | -1.9265E-06 | 3.51677E-08 | -3.71946E-10 | 1.36387E-12 |
| 15 | -1 | 1.10438E-04 | -1.14287E-06 | 2.01498E-08 | -1.88642E-10 | 6.2866E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.48 | mm | 0.0659 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 12.54 | mm | 0.0502 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
