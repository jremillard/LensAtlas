# Wide-angle lens, 9 elements, 1.8 mm, f/2.8

- lens: US11252394B2/embodiment-4
- source: US11252394B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 2.8
- half_field_deg: 90.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and imaging apparatus
including the same". It has 9 elements and 3 aspheric surfaces. The focal length is 1.8 mm at f/2.8,
with a half field of 90.2 degrees.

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
| 1 | 27.246 | 1.75 | 1.95375 / 32.3 | element 1 |
| 2 | 8.333 | 9.26 | air |  |
| 3 | -934.503 | 0.95 | 1.95375 / 32.3 | element 2, asphere |
| 4 | 11.819 | 5.54 | air |  |
| 5 | -18.679 | 1 | 1.88067 / 41.1 | element 3 |
| 6 | 13.556 | 0.65 | air |  |
| 7 | 18.4 | 1.85 | 1.89286 / 20.4 | element 4 |
| 8 | -28.681 | 17 | air |  |
| 9 | infinity | 8 | air |  |
| 10 | infinity | 2.18 | air | stop |
| 11 | 20 | 1.92 | 1.51633 / 64.1 | element 5 |
| 12 | -74.59 | 6 | air |  |
| 13 | infinity | 6 | air |  |
| 14 | 36.227 | 1.57 | 1.43875 / 94.9 | element 6, asphere |
| 15 | -32.397 | 1.43 | air |  |
| 16 | 541.636 | 2.57 | 1.43875 / 94.9 | element 7 |
| 17 | -8.431 | 0.5 | air |  |
| 18 | -12.76 | 1.2 | 1.95375 / 32.3 | element 8 |
| 19 | 79.88 | 0.5 | air |  |
| 20 | 11.804 | 2.53 | 1.43875 / 94.9 | element 9 |
| 21 | -19.379 | 13.12 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 6.44677E-05 | -5.47254E-06 | 2.43046E-07 | -6.92399E-09 | 7.73097E-11 |
| 14 | 0 | -3.11886E-04 | -3.26508E-06 | -1.1252E-07 | 0 | 0 |
| 21 | 0 | 1.15426E-07 | 1.95918E-08 | 6.6305E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.12 | mm | 0.0525 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 2.5 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
