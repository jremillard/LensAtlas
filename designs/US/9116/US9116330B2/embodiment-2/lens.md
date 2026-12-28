# Wide-angle lens, 6 elements, 2.75 mm, f/2.88

- lens: US9116330B2/embodiment-2
- source: US9116330B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.75
- f_number: 2.88
- half_field_deg: 84.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Image pickup lens and image pickup
apparatus including the same". It has 6 elements and 2 aspheric surfaces. The focal length is 2.75
mm at f/2.88, with a half field of 84.95 degrees.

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
- Half field: 84.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.846 | 0.6 | 1.6968 / 55.5 | element 1 |
| 2 | 4.609 | 1.91 | air |  |
| 3 | 16.69 | 0.5 | 1.72 / 50.2 | element 2 |
| 4 | 3.743 | 3.24 | air |  |
| 5 | 34.095 | 1 | 1.804 / 46.6 | element 3 |
| 6 | -11.487 | 1.1 | air |  |
| 7 | infinity | 2.33 | air | stop |
| 8 | 40.117 | 2.83 | 1.55332 / 71.7 | element 4, asphere |
| 9 | -4.3 | 0.4 | air | asphere |
| 10 | 9.893 | 4.34 | 1.59522 / 67.7 | element 5 |
| 11 | -4.28 | 1.64 | 1.92286 / 18.9 | element 6 |
| 12 | -84.663 | 0.97 | air |  |
| 13 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 14 | infinity | 1.031795 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -3.20074E-03 | -1.5145E-05 | -4.26332E-05 | -1.1092E-06 |
| 9 | 0.175006 | 2.7422E-04 | -8.78096E-05 | 8.80016E-06 | -1.50273E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.75 | mm | 0.011 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
