# Miniature camera lens, 6 elements, 9.081 mm, f/2.8

- lens: US10746966B2/embodiment-4
- source: US10746966B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.081
- f_number: 2.8
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD from the patent "Imaging
optical system". It has 6 elements and 12 aspheric surfaces. The focal length is 9.081 mm at f/2.8,
with a half field of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.305 | 1.17 | 1.544 / 56 | element 1, asphere |
| 2 | 6.449 | 0.424 | air | asphere |
| 3 | 31.066 | 0.611 | 1.535 / 57.1 | element 2, asphere |
| 4 | -6.202 | 0.122 | air | asphere |
| 5 | 18.265 | 0.442 | 1.661 / 20.4 | element 3, asphere |
| 6 | 3.203 | 0.369 | air | asphere |
| 7 | 4.856 | 0.403 | 1.661 / 20.4 | element 4, asphere |
| 8 | 3.464 | 0.734 | air | asphere |
| 9 | -6.689 | 0.399 | 1.544 / 56 | element 5, asphere |
| 10 | 9.5 | 0.246 | air | asphere |
| 11 | 11.896 | 0.677 | 1.661 / 20.4 | element 6, asphere |
| 12 | -10.135 | 0.1 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 2.497 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.31117 | 7.9404E-04 | -2.6067E-04 | -8.0806E-05 | -3.0135E-05 | -1.0233E-05 | -3.0357E-06 | -7.1499E-07 |
| 2 | 0 | 1.0064E-03 | -6.6577E-04 | -2.522E-04 | -6.1403E-05 | -1.3905E-05 | -3.7462E-06 | 1.3081E-06 |
| 3 | 0 | -9.9237E-06 | 1.0203E-03 | 2.3415E-04 | -2.8387E-05 | -4.7194E-05 | -2.068E-05 | -1.4143E-05 |
| 4 | 0 | -6.436E-04 | -8.4471E-04 | -3.012E-04 | -1.9537E-04 | -1.7586E-04 | -9.7762E-05 | 4.5446E-05 |
| 5 | 0 | -2.7384E-03 | -9.4757E-04 | -6.1019E-04 | -3.5273E-04 | -1.5604E-04 | -8.5653E-06 | 1.7329E-05 |
| 6 | 0 | 8.3614E-03 | 5.9487E-03 | 4.0053E-03 | 2.0994E-03 | 1.3656E-03 | 1.071E-03 | 7.5013E-04 |
| 7 | 0 | -1.0498E-02 | -2.2693E-03 | -1.9475E-04 | 1.6491E-03 | 2.32E-03 | 1.3499E-03 | -7.1875E-04 |
| 8 | 0 | 1.1806E-02 | 2.4782E-03 | 1.3242E-03 | 6.7469E-04 | 8.6565E-05 | 1.7555E-04 | -1.051E-04 |
| 9 | 0 | -2.1697E-04 | 3.4717E-03 | 1.3078E-04 | 6.5622E-06 | -9.9058E-05 | -5.3022E-05 | 1.3664E-05 |
| 10 | 0 | -7.6737E-03 | -2.155E-03 | -4.7328E-04 | 8.7678E-05 | -2.8039E-05 | -5.1983E-06 | 1.2342E-06 |
| 11 | 0 | -5.0827E-03 | -1.3185E-03 | -6.3954E-05 | -6.6865E-06 | -8.5498E-06 | -1.634E-06 | 1.6469E-06 |
| 12 | 0 | -9.4683E-03 | -3.2055E-04 | -4.2304E-05 | -2.3659E-07 | 3.8864E-06 | -5.346E-06 | 1.396E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.081 | mm | 0.0363 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- The printed aspheric formula has 1−K·c²h², but the lens is sharp only with the printed K used as
  the usual conic constant (K = 0 is a sphere).
