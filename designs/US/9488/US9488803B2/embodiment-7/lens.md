# Miniature camera lens, 6 elements, 3.01 mm, f/2.25

- lens: US9488803B2/embodiment-7
- source: US9488803B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.01
- f_number: 2.25
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens system".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.01 mm at f/2.25, with a half field
of 41 degrees.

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
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.055 | air | stop |
| 2 | 3.289 | 0.366 | 1.544 / 55.9 | element 1, asphere |
| 3 | -22.202 | 0.06 | air | asphere |
| 4 | 5.626 | 0.307 | 1.65 / 21.4 | element 2, asphere |
| 5 | 7.702 | 0.224 | air | asphere |
| 6 | -9.496 | 0.646 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.86 | 0.183 | air | asphere |
| 8 | -0.859 | 0.318 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.66 | 0.05 | air | asphere |
| 10 | 8.398 | 0.932 | 1.535 / 56.3 | element 5, asphere |
| 11 | -0.802 | 0.05 | air | asphere |
| 12 | 4.282 | 0.394 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.637 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.367 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.8914 | -2.1717E-02 | 3.7776E-01 | -1.2572E+00 | 1.2828E+00 | 2.0285E+00 | -3.6199E+00 |
| 3 | -18.951 | -1.4581E-01 | 2.2475E-01 | 5.1629E-01 | -1.5021E+00 | 6.6943E-01 | -3.4243E-01 |
| 4 | -18.109 | -3.4042E-01 | 6.0346E-01 | -1.1028E+00 | 1.0447E+00 | 1.45E-02 | -1.9141E+00 |
| 5 | -30.257 | -2.873E-01 | 1.4689E-01 | -1.5281E-01 | 1.7001E-01 | -2.7007E-01 | 1.1109E-01 |
| 6 | -1 | -1.4487E-01 | -4.1175E-02 | 1.6282E-01 | -1.4313E-01 | -1.1288E-01 | 1.2614E-01 |
| 7 | 0.41904 | -4.0908E-02 | -1.7739E-01 | 5.5016E-02 | 1.0562E-02 | 6.3826E-03 | -2.8492E-03 |
| 8 | -1.1923 | 3.114E-01 | -8.9666E-01 | 1.138E+00 | -9.237E-01 | 5.9689E-01 | -1.8309E-01 |
| 9 | -1.8478 | 1.3811E-01 | -2.6923E-01 | 3.2722E-01 | -2.4821E-01 | 1.2839E-01 | -2.8692E-02 |
| 10 | -0.71831 | -1.6735E-01 | 1.517E-01 | -9.8712E-02 | 1.4072E-02 | 2.5468E-03 | 8.3197E-04 |
| 11 | -4.6056 | -6.251E-02 | -3.3239E-02 | 1.0486E-01 | -8.3534E-02 | 2.6443E-02 | -2.7349E-03 |
| 12 | -1 | -1.538E-01 | 4.1056E-02 | -6.7412E-03 | 5.7624E-04 | 1.0584E-04 | -3.1632E-05 |
| 13 | -4.1802 | -7.1268E-02 | 2.2822E-02 | -5.9391E-03 | 1.0578E-03 | -1.3056E-04 | 8.0021E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.01 | mm | 0.012 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.29 | mm | 0.0423 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 30.37 | mm | 0.243 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.13 | mm | 0.033 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.25 | mm | 0.026 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.42 | mm | 0.0114 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.43 | mm | 0.0114 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
