# Miniature camera lens, 7 elements, 6.44 mm, f/1.66

- lens: US12117594B2/table-9
- source: US12117594B2
- example: Table 5a, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.44
- f_number: 1.66
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, lens
module, and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length is 6.44
mm at f/1.66, with a half field of 38.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6844 behind surface 1, as printed in the patent.
- F-number 1.66 (focal length divided by entrance pupil diameter).
- Half field: 38.9 degrees.
- Image: surface 17, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1785 | 0.945 | 1.55 / 56.11 | element 1, asphere |
| 2 | 24.7680 | 0.3 | air | asphere |
| 3 | 6.4643 | 0.3015 | 1.67 / 20.37 | element 2, asphere |
| 4 | 3.7184 | 0.5241 | air | asphere |
| 5 | 23.2102 | 0.8106 | 1.54 / 55.75 | element 3, asphere |
| 6 | -16.7378 | 0.3532 | air | asphere |
| 7 | -14.5398 | 0.5564 | 1.67 / 20.37 | element 4, asphere |
| 8 | -33.5892 | 0.3643 | air | asphere |
| 9 | -8.2713 | 0.5667 | 1.55 / 56.11 | element 5, asphere |
| 10 | -9.9843 | 0.1 | air | asphere |
| 11 | 3.1178 | 0.857 | 1.54 / 55.75 | element 6, asphere |
| 12 | 11.8192 | 0.8872 | air | asphere |
| 13 | 5.9656 | 0.6 | 1.54 / 55.75 | element 7, asphere |
| 14 | 1.9306 | 0.5069 | air | asphere |
| 15 | infinity | 0.21 | air |  |
| 16 | infinity | 0.435452 | air |  |
| 17 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -3.09 | 1.34E-02 | -3.01E-03 | 4.34E-03 | -4.08E-03 | 2.4E-03 | -8.7E-04 | 1.88E-04 | -2.2E-05 | 1.07E-06 |
| 2 | 6.69 | -6.35E-03 | 1.87E-03 | 4.63E-03 | -7.46E-03 | 5.73E-03 | -2.58E-03 | 6.88E-04 | -1E-04 | 6.13E-06 |
| 3 | -26.2 | -2.8E-02 | 1.09E-02 | 4.38E-03 | -1.17E-02 | 1.05E-02 | -5.43E-03 | 1.68E-03 | -2.84E-04 | 2.04E-05 |
| 4 | -8.03 | -2E-02 | 8.82E-03 | 2.33E-03 | -6.5E-03 | 4.69E-03 | -1.93E-03 | 5.15E-04 | -9.16E-05 | 9.2E-06 |
| 5 | 37.2 | -1.86E-02 | 1.54E-02 | -3.9E-02 | 5.17E-02 | -4.34E-02 | 2.27E-02 | -7.15E-03 | 1.24E-03 | -8.83E-05 |
| 6 | 62.2 | -2.86E-02 | 6.62E-03 | -4.47E-03 | 5.49E-06 | 1.97E-03 | -1.41E-03 | 4.76E-04 | -8.28E-05 | 6.04E-06 |
| 7 | 46.5 | -5.51E-02 | 2.29E-02 | -1.88E-02 | 1.26E-02 | -5.26E-03 | 1.46E-03 | -2.72E-04 | 3.07E-05 | -1.48E-06 |
| 8 | -48.8 | -4.6E-02 | 3.17E-02 | -2.84E-02 | 1.6E-02 | -5.57E-03 | 1.25E-03 | -1.82E-04 | 1.54E-05 | -5.76E-07 |
| 9 | -98 | -5.2E-03 | 3.46E-02 | -3.25E-02 | 1.47E-02 | -4.05E-03 | 7.15E-04 | -7.98E-05 | 5.12E-06 | -1.44E-07 |
| 10 | 5.37 | -1.28E-02 | 2.15E-02 | -1.52E-02 | 5.58E-03 | -1.27E-03 | 1.92E-04 | -1.86E-05 | 1.04E-06 | -2.51E-08 |
| 11 | -14 | 3.21E-02 | -1.9E-02 | 5.64E-03 | -1.48E-03 | 2.97E-04 | -3.91E-05 | 3.08E-06 | -1.28E-07 | 2.08E-09 |
| 12 | 8.41 | 2.49E-02 | -9.45E-03 | 8.37E-04 | 9.7E-05 | -3.49E-05 | 4.38E-06 | -3.03E-07 | 1.14E-08 | -1.8E-10 |
| 13 | -59.8 | -5.68E-02 | 1.06E-02 | -1.62E-03 | 2.75E-04 | -3.55E-05 | 2.88E-06 | -1.38E-07 | 3.61E-09 | -3.97E-11 |
| 14 | -5.67 | -3.3E-02 | 7.25E-03 | -1.31E-03 | 1.76E-04 | -1.6E-05 | 9.55E-07 | -3.54E-08 | 7.42E-10 | -6.71E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.44 | mm | 0.0892 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.5122 for the last distance. There the rays do not meet: they come together
  0.4355 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 55.75, 1.546 for 1.55 /
  56.11, 1.667 for 1.67 / 20.37 the focal length is 6.45 mm and the rays meet; with the printed ones
  it is 6.36 mm. These finer indices are those of common plastics and glasses with the same Abbe
  number, our choice.
- Rays in the inner 75 percent of the aperture meet within 5.4 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
