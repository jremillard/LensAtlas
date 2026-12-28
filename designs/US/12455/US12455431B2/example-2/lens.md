# Wide-angle lens, 9 elements, 7.721 mm, f/2.88

- lens: US12455431B2/example-2
- source: US12455431B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.721
- f_number: 2.88
- half_field_deg: 45.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image capturing
apparatus including the same". It has 9 elements and 3 aspheric surfaces. The focal length is 7.721
mm at f/2.88, with a half field of 45.75 degrees.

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
- Half field: 45.746 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.072 | 0.4 | 1.59522 / 67.7 | element 1 |
| 2 | 3.851 | 2.66 | air |  |
| 3 | -8.092 | 0.4 | 1.51823 / 58.9 | element 2 |
| 4 | 6.019 | 1.9 | 1.816 / 46.6 | element 3 |
| 5 | -12.534 | 1.19 | air |  |
| 6 | infinity | 1 | air | stop |
| 7 | 4.224 | 2.11 | 1.437 / 95.1 | element 4 |
| 8 | 58.578 | 0.1 | air |  |
| 9 | 6.033 | 1.47 | 1.497 / 81.6 | element 5 |
| 10 | -29.754 | 0.4 | 1.75211 / 25 | element 6 |
| 11 | 8.536 | 0.82 | air |  |
| 12 | 23.704 | 0.5 | 1.85135 / 40.1 | element 7, asphere |
| 13 | 200.01 | 1.4 | air | asphere |
| 14 | -17.843 | 0.4 | 1.816 / 46.6 | element 8 |
| 15 | 77.842 | 2.65 | air |  |
| 16 | 24.815 | 2.89 | 1.85135 / 40.1 | element 9, asphere |
| 17 | -62.373 | 0.5 | air |  |
| 18 | infinity | 0.59 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.71 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -2.25054E-03 | -7.6082E-04 | -1.64662E-05 | 0 |
| 13 | 0 | 1.38431E-03 | -6.2538E-04 | -1.06729E-05 | 4.98781E-06 |
| 16 | 0 | 2.93176E-04 | -4.11486E-06 | 8.3965E-08 | -6.67871E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.721 | mm | 0.0309 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.13 | mm | 0.0125 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.746 deg | 6.39 | mm | 0.128 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
