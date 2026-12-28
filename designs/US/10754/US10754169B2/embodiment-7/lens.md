# Telephoto lens, 16 elements, 82.9 mm, f/1.45

- lens: US10754169B2/embodiment-7
- source: US10754169B2
- example: Embodiment 7, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.9
- f_number: 1.45
- half_field_deg: 10.26
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus including the same". It has 16 elements and one aspheric surface. The focal length is 82.9
mm at f/1.45, with a half field of 10.26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.278 | 8.01 | 1.90366 / 31.3 | element 1 |
| 2 | 441.653 | 1.34 | air |  |
| 3 | 46.025 | 6.32 | 1.59522 / 67.7 | element 2 |
| 4 | 91.001 | 1.93 | air |  |
| 5 | 167.029 | 1.8 | 1.65412 / 39.7 | element 3 |
| 6 | 34.648 | 5.17 | air |  |
| 7 | 83.439 | 8.8 | 1.59522 / 67.7 | element 4 |
| 8 | -63.374 | 1.8 | 1.65412 / 39.7 | element 5 |
| 9 | 68.327 | 14.73 | air |  |
| 10 | 73.217 | 1.2 | 1.7552 / 27.5 | element 6 |
| 11 | 26.079 | 9.93 | 1.8515 / 40.8 | element 7 |
| 12 | 1003.533 | 2.5 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 221.064 | 1 | 1.74 / 28.3 | element 8 |
| 15 | 36.374 | 5.92 | air |  |
| 16 | -62.993 | 1 | 1.65412 / 39.7 | element 9 |
| 17 | 39.204 | 4.79 | 1.92286 / 20.9 | element 10 |
| 18 | 233.209 | 2 | air |  |
| 19 | 51.629 | 8.16 | 1.497 / 81.5 | element 11 |
| 20 | -46.493 | 1.2 | 1.74077 / 27.8 | element 12 |
| 21 | 35.301 | 6.34 | 1.91082 / 35.3 | element 13 |
| 22 | 165.22 | 0.23 | air |  |
| 23 | 103.224 | 7.51 | 2.001 / 29.1 | element 14 |
| 24 | -55.857 | 1.4 | 1.5927 / 35.3 | element 15 |
| 25 | 44.648 | 6.71 | 1.8322 / 40.1 | element 16 |
| 26 | -630.797 | 37.97 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 26 | -310.292 | 3.88746E-06 | 2.10533E-09 | -1.64144E-12 | 4.30538E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.9 | mm | 0.332 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.97 | mm | 0.152 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.26 deg | 15 | mm | 0.3 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
