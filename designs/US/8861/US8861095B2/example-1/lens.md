# Miniature camera lens, 6 elements, 4.2 mm, f/2.1

- lens: US8861095B2/example-1
- source: US8861095B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 2.1
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.2 mm at f/2.1, with a half field of 35.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.471 | 0.741 | 1.535 / 56.1 | element 1, asphere |
| 2 | -41.542 | 0.023 | air | stop, asphere |
| 3 | 7.688 | 0.274 | 1.6355 / 24 | element 2, asphere |
| 4 | 2.282 | 0.569 | air | asphere |
| 5 | -9.015 | 0.336 | 1.6355 / 24 | element 3, asphere |
| 6 | -10.214 | 0.056 | air | asphere |
| 7 | -7.358 | 0.369 | 1.535 / 56.1 | element 4, asphere |
| 8 | -14.505 | 0.045 | air | asphere |
| 9 | -6.877 | 0.407 | 1.535 / 56.1 | element 5, asphere |
| 10 | -5.636 | 0.088 | air | asphere |
| 11 | 1.899 | 0.771 | 1.535 / 56.1 | element 6, asphere |
| 12 | 1.509 | 0.2 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.739 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.471E-05 | 2.081E-03 | 1.807E-02 | -7.882E-02 | 9.308E-02 | -4.401E-02 | 0 |
| 2 | 0 | -4.05E-02 | 1.641E-01 | -2.787E-01 | 1.737E-01 | 1.68E-02 | -5.626E-02 | 0 |
| 3 | 0 | -8.966E-02 | 2.901E-01 | -5.618E-01 | 7.291E-01 | -5.072E-01 | 1.446E-01 | 0 |
| 4 | 0 | -2.732E-02 | 1.022E-01 | -1.233E-01 | 4.211E-01 | -5.788E-01 | 3.509E-01 | 0 |
| 5 | 0 | -4.663E-02 | -3.118E-01 | 5.053E-01 | -6.105E-01 | 5.949E-01 | -2.568E-01 | 0 |
| 6 | 0 | -4.837E-02 | -1.934E-01 | 2.493E-01 | -7.491E-02 | 0 | 0 | 0 |
| 7 | 0 | -2.898E-01 | 5.505E-01 | -4E-01 | 1.407E-01 | -2.086E-02 | 0 | 0 |
| 8 | 0 | -3.946E-01 | 7.716E-01 | -8.063E-01 | 5.242E-01 | -2.067E-01 | 4.482E-02 | -4.122E-03 |
| 9 | 0 | 3.005E-01 | -3.073E-01 | 1.09E-01 | -1.396E-02 | 2.132E-03 | -1.119E-03 | 1.661E-04 |
| 10 | 0 | 3.418E-01 | -2.946E-01 | 1.103E-01 | -1.433E-02 | -4.78E-03 | 1.983E-03 | -1.984E-04 |
| 11 | -0.7791 | -2.718E-01 | 1.638E-01 | -6.543E-02 | 1.101E-02 | 2.571E-04 | -2.639E-04 | 1.996E-05 |
| 12 | -6.551 | -8.91E-02 | 2.743E-02 | -4.841E-03 | -1.927E-03 | 1.152E-03 | -2.096E-04 | 1.322E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
