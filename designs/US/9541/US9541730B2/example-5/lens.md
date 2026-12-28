# Miniature camera lens, 7 elements, 5.58 mm, f/2.3

- lens: US9541730B2/example-5
- source: US9541730B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.58
- f_number: 2.3
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 5.58 mm at f/2.3, with a half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.975 | 0.875 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 21.088 | 0.056 | air | asphere |
| 3 | 64.594 | 0.3 | 1.6355 / 24 | element 2, asphere |
| 4 | 7.407 | 0.425 | air | asphere |
| 5 | -36.756 | 0.518 | 1.6355 / 24 | element 3, asphere |
| 6 | 71.409 | 0.204 | air | asphere |
| 7 | -13.891 | 0.481 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -4.859 | 0.138 | air | asphere |
| 9 | 12.382 | 0.51 | 1.6355 / 24 | element 5, asphere |
| 10 | 6.912 | 0.224 | air | asphere |
| 11 | 27.816 | 0.601 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 8.508 | 0.231 | air | asphere |
| 13 | 7.135 | 0.995 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 3.387 | 0.2 | air | asphere |
| 15 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.576 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.278E-04 | -1.403E-03 | -4.651E-04 | -1.011E-03 | 7.232E-04 | -2.463E-04 | -2.287E-04 |
| 2 | 0 | -6.203E-02 | 3.291E-02 | -2.6E-03 | -4.935E-03 | -1.725E-03 | 1.706E-04 | 4.54E-04 |
| 3 | 0 | -6.75E-02 | 6.133E-02 | -8.453E-03 | -5.173E-03 | -9.866E-04 | 6.041E-04 | 4.871E-04 |
| 4 | 0 | -1.742E-02 | 3.662E-02 | -2.816E-03 | -2.223E-03 | 1.767E-03 | 6.276E-04 | 1.073E-04 |
| 5 | 0 | -4.626E-02 | 6.154E-03 | 4.691E-03 | 2.075E-03 | 5.021E-04 | -1.188E-04 | -2.322E-05 |
| 6 | 0 | -4.184E-02 | 4.595E-03 | 6.699E-03 | 3.035E-04 | -7.876E-05 | 2.209E-04 | 1.587E-05 |
| 7 | 0 | -3.634E-03 | -3.239E-03 | 6.387E-03 | -2.848E-04 | -3.207E-03 | 1.763E-03 | -2.88E-04 |
| 8 | 0 | 1.463E-02 | 7.468E-03 | -1.421E-03 | -3.737E-03 | 2.61E-03 | -6.962E-04 | 6.206E-05 |
| 9 | 0 | -1.642E-02 | -2.897E-03 | -2.927E-03 | -1.681E-04 | 7.413E-04 | -2.229E-04 | 2.081E-05 |
| 10 | 0 | -2.26E-02 | -1.11E-03 | -2.878E-05 | 1.538E-05 | 1.588E-05 | 2.34E-06 | -6.326E-07 |
| 11 | 0 | -2.844E-02 | 1.759E-03 | 1.481E-04 | 1.121E-05 | 1.397E-06 | 2.517E-07 | -1.012E-07 |
| 12 | 0 | -6.661E-03 | -6.014E-04 | -6.966E-06 | 3.555E-06 | -6.631E-08 | -1.04E-07 | 1.185E-08 |
| 13 | 0 | -3.493E-02 | 8.293E-03 | -1.304E-03 | 1.039E-04 | -1.2E-05 | 1.657E-06 | -7.841E-08 |
| 14 | 0 | -4.589E-02 | 8.687E-03 | -1.777E-03 | 2.358E-04 | -2.035E-05 | 9.675E-07 | -1.964E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.58 | mm | 0.0223 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
