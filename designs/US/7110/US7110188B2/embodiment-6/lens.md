# Camera lens, 5 elements, 6.3 mm, f/2.88

- lens: US7110188B2/embodiment-6
- source: US7110188B2
- example: Embodiment 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.3
- f_number: 2.88
- half_field_deg: 29.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Small imaging lens and imaging
apparatus". It has 5 elements and 6 aspheric surfaces. The focal length is 6.3 mm at f/2.88, with a
half field of 29.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.765 | 1 | 1.525 / 56.5 | element 1, asphere |
| 2 | -3.014 | 0.15 | air | asphere |
| 3 | infinity | 0.25 | air | stop in the patent, stop |
| 4 | 3.756 | 2.2 | 1.7859 / 44.2 | 3 in the patent, element 2 |
| 5 | -3 | 0.5 | 1.74077 / 27.8 | 4 in the patent, element 3 |
| 6 | 5.487 | 1.72 | air | 5 in the patent |
| 7 | -1.635 | 0.85 | 1.525 / 56 | 6 in the patent, element 4, asphere |
| 8 | -1.687 | 0.2 | air | 7 in the patent, asphere |
| 9 | 36.282 | 1.88 | 1.525 / 56 | 8 in the patent, element 5, asphere |
| 10 | -34.743 | 0.35 | air | 9 in the patent, asphere |
| 11 | infinity | 0.4 | 1.51633 / 64.1 | 10 in the patent |
| 12 | infinity | 0.2 | air | 11 in the patent |
| 13 | infinity | 0.5 | 1.51633 / 64.1 | 12 in the patent |
| 14 | infinity | 0.592084 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.195571 | 7.74149E-03 | 9.31856E-06 | 1.82163E-04 | 0 | 0 |
| 2 | -0.476695 | 3.03025E-03 | -2.75262E-04 | 6.79822E-05 | 0 | 0 |
| 7 | -3.14713 | -9.56571E-02 | 1.68808E-02 | 1.00757E-04 | 6.89535E-05 | -5.12878E-05 |
| 8 | -0.76043 | -1.5868E-03 | -2.10354E-03 | 1.90493E-03 | -3.25846E-05 | -1.5745E-05 |
| 9 | 0.807509 | 2.59424E-03 | -4.99096E-04 | 3.87317E-05 | -7.18905E-07 | -1.09581E-08 |
| 10 | -0.01 | -3.87683E-03 | -3.3551E-04 | 7.30023E-05 | -5.64493E-06 | 1.68662E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
