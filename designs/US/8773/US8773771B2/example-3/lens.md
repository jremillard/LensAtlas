# Miniature camera lens, 4 elements, 3 mm, f/2.4

- lens: US8773771B2/example-3
- source: US8773771B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.4
- half_field_deg: 37.59
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 4 elements and 7 aspheric surfaces. The focal length
is 3 mm at f/2.4, with a half field of 37.59 degrees.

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
- Half field: 37.59 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop |
| 2 | 2.229 | 0.76 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -1.462 | 0.05 | air | asphere |
| 4 | -3.353 | 0.4 | 1.58366 / 30.31 | element 2, asphere |
| 5 | 2.059 | 0.44 | air | asphere |
| 6 | -3.763 | 0.72 | 1.53368 / 55.9 | element 3, asphere |
| 7 | -0.621 | 0.11 | air | asphere |
| 8 | -7.308 | 0.4 | 1.53368 / 55.9 | element 4 |
| 9 | 0.798 | 0.68 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.514 | -8.12697E-02 | -4.16126E-02 | -2.31151E-01 | 1.0028E-01 | -3.39736E-02 | 0 | 0 |
| 3 | -10.904 | -3.59641E-01 | 3.53525E-01 | -2.22629E-01 | -2.40573E-02 | 2.20672E-02 | 0 | 0 |
| 4 | -61.131 | -2.5847E-01 | 1.56163E-01 | 2.42073E-01 | -6.6067E-02 | -6.01968E-02 | 0 | 0 |
| 5 | -12.191 | 5.492E-02 | -7.45112E-02 | 4.08911E-02 | 3.32303E-02 | -6.79141E-03 | 0 | 0 |
| 6 | -3.13 | -1.33869E-01 | 3.47279E-01 | -2.78762E-01 | 7.26884E-02 | 4.90912E-03 | 3.78657E-03 | -6.27607E-03 |
| 7 | -3.225 | -2.91463E-01 | 3.37034E-01 | -1.0618E-01 | 1.36846E-02 | 9.02189E-04 | 2.25666E-04 | 3.13157E-04 |
| 9 | -7.007 | -8.10539E-02 | 2.18068E-02 | -4.9541E-03 | 4.16042E-04 | -4.69055E-06 | -9.02657E-07 | -1.4425E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.59 deg | 2.291 | mm | 0.0458 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
