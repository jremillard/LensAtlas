# Miniature camera lens, 6 elements, 3.14 mm, f/2.2

- lens: US9277152B2/embodiment-4
- source: US9277152B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.14
- f_number: 2.2
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.14 mm at f/2.2, with a half field of 40.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.185 | 0.34 | 1.535 / 55.7 | element 1, asphere |
| 2 | 2.774 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 1.722 | 0.402 | 1.544 / 55.9 | element 2, asphere |
| 5 | 4.228 | 0.144 | air | asphere |
| 6 | 9.95 | 0.338 | 1.64 / 23.3 | element 3, asphere |
| 7 | 3.605 | 0.206 | air | asphere |
| 8 | -7.293 | 0.45 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.646 | 0.345 | air | asphere |
| 10 | 6.663 | 0.37 | 1.53 / 55.8 | element 5, asphere |
| 11 | 3.004 | 0.221 | air | asphere |
| 12 | 1.38 | 0.462 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.007 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.205 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.0762 | 2.5038E-03 | 1.1012E-01 | -3.4046E-01 | 4.2675E-01 | -2.3773E-01 | 0 | 0 |
| 2 | 1.2428 | -4.2034E-01 | 8.2615E-01 | -1.6439E+00 | 2.0656E+00 | -1.2291E+00 | 0 | 0 |
| 4 | 0.81919 | -4.1665E-01 | 6.2441E-01 | -1.3433E+00 | 1.8205E+00 | -1.3491E+00 | -9.8433E-02 | 0 |
| 5 | 17.566 | -3.2052E-01 | -2.854E-02 | 2.5969E-01 | -6.5996E-01 | 6.4214E-01 | -4.1222E-01 | 0 |
| 6 | 1.7751 | -3.2484E-01 | 1.303E-02 | 2.9339E-01 | -1.7576E-02 | -2.7641E-01 | 1.7876E-01 | 0 |
| 7 | -10 | -8.9809E-02 | 4.5547E-02 | 1.0847E-01 | -1.5147E-01 | 5.2428E-02 | 1.6392E-02 | 0 |
| 8 | 3 | 7.2043E-02 | -5.5384E-02 | 3.8333E-01 | -7.3502E-01 | 6.0032E-01 | -1.9542E-01 | 0 |
| 9 | -10 | -2.0564E-01 | 2.8057E-01 | -1.7492E-01 | 1.2171E-01 | -4.2792E-02 | -2.7381E-03 | 0 |
| 10 | -10 | 8.3844E-02 | -2.1547E-01 | 1.4031E-01 | -4.4572E-02 | 1.7226E-03 | 4.0977E-04 | 0 |
| 11 | -10 | 1.4598E-01 | -3.2036E-01 | 2.9409E-01 | -1.6989E-01 | 6.0058E-02 | -1.1968E-02 | 1.0239E-03 |
| 12 | -2.0085 | -2.2342E-01 | 3.4061E-02 | 1.9776E-02 | -1.045E-02 | 2.1787E-03 | -2.1489E-04 | 7.7919E-06 |
| 13 | -2.3577 | -1.9731E-01 | 1.0368E-01 | -4.385E-02 | 1.2964E-02 | -2.384E-03 | 2.4281E-04 | -1.042E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.14 | mm | 0.0126 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 16 | mm | 0.128 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.05 | mm | 0.0404 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.02 | mm | 0.0722 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.8 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.7 | mm | 0.0856 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -12.24 | mm | 0.0979 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
