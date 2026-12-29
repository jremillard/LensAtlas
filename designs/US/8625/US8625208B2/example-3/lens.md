# Miniature camera lens, 5 elements, 4.37 mm

- lens: US8625208B2/example-3
- source: US8625208B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.37
- f_number: 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.37 mm.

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
- Field: image heights up to 2.856.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.31 | air | stop |
| 2 | 1.582 | 0.71 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -14.734 | 0.03 | air | asphere |
| 4 | 9.403 | 0.34 | 1.6142 / 25.59 | element 2, asphere |
| 5 | 1.809 | 0.55 | air | asphere |
| 6 | -35.816 | 0.55 | 1.54455 / 55.96 | element 3, asphere |
| 7 | -5.163 | 0.28 | air | asphere |
| 8 | -3.994 | 0.58 | 1.54455 / 55.96 | element 4, asphere |
| 9 | -1.168 | 0.49 | air | asphere |
| 10 | -1 | 0.34 | 1.53368 / 55.9 | element 5, asphere |
| 11 | -9.685 | 0.31 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.253 | 7.90191E-03 | -1.2456E-02 | 3.07739E-02 | 0 | 0 | 0 |
| 3 | -571.08 | 6.24043E-02 | -4.81337E-02 | 7.566E-02 | 0 | 0 | 0 |
| 4 | -191.722 | 2.11486E-02 | -8.74044E-02 | 9.5313E-02 | -4.43688E-02 | 0 | 0 |
| 5 | 1.395 | -7.94063E-02 | 4.11414E-02 | -5.08455E-02 | 2.81381E-02 | 0 | 0 |
| 6 | 0 | -1.93547E-02 | -2.80371E-02 | 4.12299E-02 | -8.41747E-03 | 0 | 0 |
| 7 | -3.638 | 1.21548E-02 | -5.72345E-02 | -1.54447E-02 | 1.81783E-02 | 0 | 0 |
| 8 | 1.119 | -5.92396E-02 | 9.68108E-02 | -1.06343E-01 | 3.51129E-02 | -2.24308E-03 | 0 |
| 9 | -0.577 | 1.81164E-02 | 7.11401E-02 | -1.79679E-02 | 2.28202E-03 | 8.1281E-05 | 0 |
| 10 | -1.706 | 4.73943E-02 | -8.21518E-03 | 8.52622E-04 | 1.30597E-04 | -1.79516E-05 | -3.82657E-06 |
| 11 | -585.788 | -2.20897E-02 | 2.54385E-03 | -8.2371E-04 | 3.3588E-05 | 1.05741E-05 | -1.46047E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.37 | mm | 0.0175 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
