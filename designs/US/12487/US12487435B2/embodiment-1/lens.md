# Miniature camera lens, 5 elements, 3.05 mm, f/2.48

- lens: US12487435B2/embodiment-1
- source: US12487435B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.05
- f_number: 2.48
- half_field_deg: 43.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens from the patent "Optical lens assembly and photographing module". It has 5
elements and 10 aspheric surfaces. The focal length is 3.05 mm at f/2.48, with a half field of 43.25
degrees.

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
- Half field: 43.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.215 | air | stop |
| 2 | 0.88 | 0.381 | 1.545 / 56 | element 1, asphere |
| 3 | 2.859 | 0.049 | air | asphere |
| 4 | 52.165 | 0.202 | 1.671 / 19.2 | element 2, asphere |
| 5 | 5.48 | 0.253 | air | asphere |
| 6 | -3.423 | 0.207 | 1.661 / 20.4 | element 3, asphere |
| 7 | -4.602 | 0.303 | air | asphere |
| 8 | -2.438 | 0.587 | 1.545 / 56 | element 4, asphere |
| 9 | -0.782 | 0.191 | air | asphere |
| 10 | -1.451 | 0.366 | 1.545 / 56 | element 5, asphere |
| 11 | 1.918 | 0.449 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.79695 | 3.3627E-02 | 2.661E+00 | -2.8666E+01 | 2.2052E+02 | -1.2194E+03 | 4.6518E+03 | -1.1266E+04 |
| 3 | -90.001 | 4.6147E-01 | -6.3757E+00 | 6.4603E+01 | -4.837E+02 | 2.2977E+03 | -6.6764E+03 | 1.1286E+04 |
| 4 | -88.695 | -9.7977E-02 | 2.3722E+00 | -3.4004E+01 | 3.4259E+02 | -2.2294E+03 | 9.4775E+03 | -2.5152E+04 |
| 5 | -1.4209 | 2.7893E-02 | 6.4268E+00 | -9.2299E+01 | 8.4485E+02 | -4.4599E+03 | 1.336E+04 | -1.962E+04 |
| 6 | 34.242 | -2.3607E-01 | -2.9846E+00 | 4.3531E+01 | -3.3474E+02 | 1.2881E+03 | -1.1541E+03 | -8.7794E+03 |
| 7 | 9.7207 | -2.986E-01 | 1.0031E-01 | -1.0045E+00 | 1.0124E+01 | -4.2249E+01 | 9.6736E+01 | -1.1573E+02 |
| 8 | 0.80712 | -1.7876E-01 | 1.5298E-02 | 7.5425E-02 | 4.0468E-01 | -6.0462E-01 | 3.3043E-01 | -8.7509E-02 |
| 9 | -3.0343 | -6.5313E-02 | -2.7184E-01 | 7.7151E-01 | -7.0511E-01 | 3.894E-01 | -2.3397E-01 | 1.3578E-01 |
| 10 | -12.935 | -2.3834E-01 | 2.6058E-01 | -9.6691E-02 | -1.9838E-02 | 3.5601E-02 | -1.6142E-02 | 3.8007E-03 |
| 11 | -27.916 | -9.6522E-02 | -3.5233E-03 | 7.5861E-02 | -8.924E-02 | 5.4151E-02 | -1.9385E-02 | 4.0881E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.5233E+04 | -8.7233E+03 |
| 3 | -1.0122E+04 | 3.8935E+03 |
| 4 | 3.7467E+04 | -2.3553E+04 |
| 5 | 5.8876E+03 | 1.1367E+04 |
| 6 | 3.0865E+04 | -3.1359E+04 |
| 7 | 6.1429E+01 | -8.8336E+00 |
| 8 | 1.3343E-02 | -1.3635E-03 |
| 9 | -4.4696E-02 | 5.7215E-03 |
| 10 | -4.7358E-04 | 2.4735E-05 |
| 11 | -4.6679E-04 | 2.2173E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.05 | mm | 0.0122 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
