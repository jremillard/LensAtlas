# Miniature camera lens, 2 elements, 1.339 mm, f/3.2

- lens: US7852573B2/example-4
- source: US7852573B2
- example: Practical Example 4, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.339
- f_number: 3.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Komatsulite Mfg. Co., Ltd. from the patent "Image taking lens". It has 2
elements and 4 aspheric surfaces. The focal length is 1.339 mm at f/3.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.02 | air | stop in the patent, stop |
| 2 | 0.723 | 0.28 | 1.509 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 1.303 | 0.168 | air | 2 in the patent, asphere |
| 4 | 1.119 | 0.468 | 1.509 / 56.2 | 3 in the patent, element 2, asphere |
| 5 | -20 | 0.1 | air | 4 in the patent, asphere |
| 6 | infinity | 0.3 | 1.562 / 64.17 | 5 in the patent |
| 7 | infinity | 0.486096 | air | 6 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.388 | -2.128E-01 | -3.206E+01 | 4.118E+02 | -7.724E+02 | 0 |
| 3 | -50.89 | -1.266E+00 | 1.424E+01 | -3.766E+02 | 1.954E+03 | 0 |
| 4 | -37.36 | -1.053E+00 | 1.175E+00 | -3.507E+01 | -9.363E+01 | -2.921E+03 |
| 5 | 0 | 1.107E-01 | -1.21E+00 | 3.455E-01 | -4.553E+00 | 1.581E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.339 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
