# Miniature camera lens, 3 elements, 2.54 mm, f/2.6

- lens: US9244254B2/example-5
- source: US9244254B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.54
- f_number: 2.6
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.54 mm at f/2.6, with a half field of 41.5 degrees.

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
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.014 | 0.516 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 1.737 | 0.206 | air | asphere |
| 3 | -66.072 | 0.32 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -7.586 | 0.401 | air | asphere |
| 5 | 1.816 | 0.834 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 1.775 | 0.12 | air | asphere |
| 7 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.577 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.07E-02 | 6.298E-01 | -3.426E+00 | -1.689E+01 | 8.129E+01 | 3.015E+02 | -1.175E+03 |
| 2 | 0 | -3.556E-02 | 3.876E-01 | 3.229E+00 | -1.028E+01 | -2.119E+01 | 1.38E+02 | -1.51E+02 |
| 3 | 0 | -1.002E+00 | 4.153E+00 | -1.689E+01 | 3.589E+01 | -1.958E+01 | 1.054E+01 | -6.462E+01 |
| 4 | 0 | -1.053E+00 | 2.855E+00 | -7.483E+00 | 1.004E+01 | -2.327E+00 | 1.869E+00 | -3.86E+00 |
| 5 | 0 | -6.588E-01 | 3.478E-01 | -1.78E-01 | -2.327E-01 | 3.026E-01 | 1.966E-02 | -6.249E-02 |
| 6 | 0 | -2.639E-01 | 2.456E-02 | 2.993E-02 | -1.217E-02 | -7.583E-03 | 5.34E-03 | -9.198E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.54 | mm | 0.0102 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.65 | mm | 0.0292 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16 | mm | 0.128 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 24.08 | mm | 0.193 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
