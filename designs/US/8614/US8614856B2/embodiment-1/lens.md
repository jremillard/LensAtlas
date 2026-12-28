# Miniature camera lens, 4 elements, 4.559 mm, f/2.8

- lens: US8614856B2/embodiment-1
- source: US8614856B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.559
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens for solid-state imaging
element". It has 4 elements and 8 aspheric surfaces. The focal length is 4.559 mm at f/2.8.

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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.744 | 0.632 | 1.5247 / 56.2 | element 1, stop, asphere |
| 2 | -4.299 | 0.031 | air | asphere |
| 3 | -181.071 | 0.35 | 1.6142 / 25.6 | element 2, asphere |
| 4 | 2.333 | 0.85 | air | asphere |
| 5 | -1.434 | 0.614 | 1.5441 / 56 | element 3, asphere |
| 6 | -0.862 | 0.068 | air | asphere |
| 7 | -1677000 | 0.619 | 1.5247 / 56.2 | element 4, asphere |
| 8 | 1.659 | 0.5 | air | asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 1.347 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.037 | -2.775E-02 | -1.855E-02 | -5.349E-02 | 4.01E-02 | -6.362E-02 | 0 | 0 |
| 2 | 0.698 | 2.256E-02 | -6.895E-02 | -8.736E-02 | 1.2462E-01 | -6.803E-02 | 0 | 0 |
| 3 | 15510 | 5.477E-02 | -1.015E-02 | -6.907E-02 | 1.1275E-01 | -3.314E-02 | 0 | 0 |
| 4 | 0.098 | 3.851E-02 | 4.6E-02 | -6.666E-03 | -2.719E-03 | 1.068E-02 | 0 | 0 |
| 5 | 0.017 | 8.349E-03 | -7.57E-02 | 1.5322E-01 | -9.936E-03 | -2.095E-02 | 0 | 0 |
| 6 | -3.259 | -2.1165E-01 | 1.3221E-01 | -7.35E-02 | 5.133E-02 | -1.016E-03 | -5.183E-03 | 0 |
| 7 | 706900000000 | -7.219E-02 | -9.108E-03 | 4.658E-02 | -3.486E-02 | 1.055E-02 | -1.131E-03 | 0 |
| 8 | -13.518 | -1.113E-01 | 5.642E-02 | -2.885E-02 | 1.081E-02 | -2.899E-03 | 4.632E-04 | -3.321E-05 |
| 10 | 0.05477 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.559 | mm | 0.0182 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
