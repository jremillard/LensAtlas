# Miniature camera lens, 4 elements, 4.3 mm, f/2.8

- lens: US10761296B2/example-1
- source: US10761296B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 2.8
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 4.3 mm at f/2.8, with a half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | -5.9456 | 0.6355 | 1.544 / 55.57 | element 1, asphere |
| 3 | -1.9325 | 0.7677 | air | asphere |
| 4 | -10.0578 | 0.5982 | 1.65 / 21.54 | element 2, asphere |
| 5 | 7.5808 | 0.1471 | air | asphere |
| 6 | -5.7428 | 2.5942 | 1.535 / 55.66 | element 3, asphere |
| 7 | -1.4113 | 0.05 | air | asphere |
| 8 | 2.162 | 0.7895 | 1.65 / 21.54 | element 4, asphere |
| 9 | 1.1077 | 1.3 | air | asphere |
| 10 | infinity | 0.665 | 1.517 / 64.17 |  |
| 11 | infinity | 0.6273 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.425817E-02 | -6.151775E-02 | -3.902822E-02 | 3.493176E-01 | -7.208485E-01 | 4.370831E-01 |
| 3 | 0.03973568 | -6.541126E-02 | -6.988512E-03 | 1.208546E-03 | 2.589828E-03 | -2.811625E-02 | 1.448336E-02 |
| 4 | 0 | -1.234928E-01 | 3.617031E-02 | 4.814081E-04 | -4.439204E-04 | -1.267462E-03 | 3.280395E-04 |
| 5 | 5.534241 | -7.81703E-02 | 2.680906E-02 | -6.571213E-03 | 1.915016E-03 | -4.090292E-04 | 2.632294E-05 |
| 6 | 0 | 4.301271E-02 | -2.677901E-02 | 1.110481E-02 | -2.317089E-03 | 2.334286E-04 | -1.303587E-05 |
| 7 | -0.917234 | 4.351251E-02 | -1.240947E-02 | 2.186816E-03 | -1.719243E-04 | -1.061003E-05 | 1.837264E-06 |
| 8 | -6.75115 | -1.75795E-03 | -5.110627E-03 | 9.83867E-04 | -7.849622E-05 | -9.250147E-07 | 1.311922E-07 |
| 9 | -3.36705 | -1.883674E-02 | 1.65048E-03 | -1.167193E-05 | -1.49983E-05 | 9.968423E-07 | -1.327252E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.7 deg | 3.3 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
