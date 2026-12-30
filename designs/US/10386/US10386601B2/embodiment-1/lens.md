# Miniature camera lens, 6 elements, 4.093 mm, f/2

- lens: US10386601B2/embodiment-1
- source: US10386601B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.093
- f_number: 2
- half_field_deg: 40.63
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.093 mm at f/2, with a half field of 40.63
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.281 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.63 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.796 | 0.402 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.108 | 0.148 | air | asphere |
| 3 | 2.363 | 0.486 | 1.514 / 56.8 | element 2, asphere |
| 4 | 6.512 | 0.345 | air | asphere |
| 5 | -264.306 | 0.217 | 1.621877 / 20 | element 3, asphere |
| 6 | -98.641 | 0.261 | air | asphere |
| 7 | -2.795 | 0.503 | 1.742077 / 57 | element 4, asphere |
| 8 | -1.505 | 0.036 | air | asphere |
| 9 | -1.612 | 0.256 | 1.614 / 25.6 | element 5, asphere |
| 10 | -6.218 | 0.281 | air | asphere |
| 11 | 1.755 | 0.871 | 1.707661 / 46.46 | element 6, asphere |
| 12 | 1.725 | 0.749 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.726 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.41718 | -1.9338859E-02 | 3.481939E-03 | -1.2959576E-02 | 1.4393577E-02 | -1.0109806E-02 | 2.822803E-03 | -8.33E-04 |
| 2 | -0.19404 | -4.2018536E-02 | -2.179058E-03 | 3.952064E-03 | -4.651771E-03 | -1.282626E-02 | 7.734172E-03 | -2.87329E-03 |
| 3 | -5.5942 | 3.875733E-03 | -4.2893134E-02 | 5.51115E-04 | 3.5771718E-02 | -7.1680902E-02 | 2.8710898E-02 | -2.624364E-03 |
| 4 | 12.046 | -4.7185841E-02 | -3.1883507E-02 | -4.0500477E-02 | 5.6164394E-02 | -6.7739738E-02 | 2.7830816E-02 | -9.07607E-04 |
| 5 | -34861000000 | -9.4159735E-02 | -4.9475656E-02 | -6.4876716E-02 | -1.0610422E-02 | 2.9118377E-02 | 4.606847E-03 | -1.75886E-03 |
| 6 | -101630000 | -6.5225466E-02 | 3.4614391E-02 | -1.4101621E-01 | 1.5341279E-01 | -8.5518891E-02 | 2.0630917E-02 | -5.05645E-04 |
| 7 | 3.0057 | -5.1732352E-02 | 4.0499073E-02 | 8.0988614E-02 | -5.3764408E-02 | -1.1917456E-02 | 1.97E-02 | -4.34E-03 |
| 8 | -0.33539 | 1.0225405E-02 | -3.3499107E-02 | 6.0426296E-02 | -3.7937689E-02 | 1.7564942E-02 | -2.76E-03 | 3.47E-05 |
| 9 | -6.0771 | 3.8928189E-02 | -1.9723224E-01 | 3.5719277E-01 | -4.3050731E-01 | 3.03E-01 | -1.11E-01 | 1.63E-02 |
| 10 | 2.2815 | -1.5542846E-01 | 2.3751449E-01 | -2.5542128E-01 | 1.71E-01 | -6.39E-02 | 1.24E-02 | -9.78E-04 |
| 11 | -9.4071 | -1.5542846E-01 | 2.9633654E-02 | -2.006543E-03 | -2.6235E-04 | 1.30715E-05 | 7.28E-06 | -6.94E-07 |
| 12 | -5.6881 | -1.0860102E-01 | 1.6899136E-02 | -3.02066E-03 | 3.26E-04 | -1.8E-05 | 3.67E-07 | -2.27E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.093 | mm | 0.0164 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 40.63 deg | 3.512 | mm | 0.105 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
