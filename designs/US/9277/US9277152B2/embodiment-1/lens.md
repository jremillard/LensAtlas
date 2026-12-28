# Miniature camera lens, 6 elements, 3.83 mm, f/2.3

- lens: US9277152B2/embodiment-1
- source: US9277152B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2.3
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.83 mm at f/2.3, with a half field of 35.7 degrees.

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
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.207 | air | stop |
| 2 | 1.582 | 0.428 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.582 | 0.1 | air | asphere |
| 4 | 1.421 | 0.294 | 1.535 / 56.3 | element 2, asphere |
| 5 | 1.969 | 0.31 | air | asphere |
| 6 | -5.971 | 0.407 | 1.65 / 21.4 | element 3, asphere |
| 7 | -8.334 | 0.124 | air | asphere |
| 8 | -4.244 | 0.326 | 1.65 / 21.4 | element 4, asphere |
| 9 | -16.175 | 0.163 | air | asphere |
| 10 | 2.264 | 0.32 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.762 | 0.08 | air | asphere |
| 12 | 1.382 | 0.846 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.905 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.565 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.9509 | 9.5041E-02 | 1.2142E-01 | -4.4268E-01 | 5.7202E-01 | -3.0451E-01 | 0 | 0 |
| 3 | -1.3297 | -4.368E-01 | 1.0543E+00 | -1.9294E+00 | 1.9602E+00 | -8.7636E-01 | 0 | 0 |
| 4 | -0.26609 | -5.4993E-01 | 9.8743E-01 | -1.6509E+00 | 1.7333E+00 | -1.0201E+00 | 1.9115E-01 | 0 |
| 5 | 2.8107 | -3.0423E-01 | 2.7712E-02 | 2.0176E-01 | -7.4778E-01 | 6.6906E-01 | -1.8951E-01 | 0 |
| 6 | -6.2127 | -2.3644E-01 | -2.2746E-02 | 2.0645E-01 | 6.9503E-02 | -1.5057E-01 | 8.4938E-02 | 0 |
| 7 | -6.3205 | -2.0486E-01 | 2.5717E-02 | 2.7517E-01 | -1.2603E-01 | -3.402E-02 | 6.4413E-02 | 0 |
| 8 | -55.881 | -8.8174E-02 | 5.105E-02 | 3.7529E-01 | -7.8986E-01 | 6.1918E-01 | -1.9165E-01 | 0 |
| 9 | -10 | -9.9464E-02 | 2.716E-01 | -2.3245E-01 | 1.1142E-01 | -3.4357E-02 | 5.1992E-03 | 0 |
| 10 | -8.4309 | 3.8776E-02 | -2.0945E-01 | 1.5818E-01 | -4.5554E-02 | -8.4776E-03 | 4.8791E-03 | 0 |
| 11 | -10 | 9.0914E-02 | -3.0333E-01 | 2.9593E-01 | -1.7384E-01 | 6.0392E-02 | -1.1509E-02 | 8.8304E-04 |
| 12 | -6.8383 | -1.4784E-01 | 3.0879E-02 | 1.759E-02 | -1.0432E-02 | 2.2159E-03 | -2.0971E-04 | 6.6879E-06 |
| 13 | -0.82011 | -2.0225E-01 | 9.9233E-02 | -4.226E-02 | 1.2919E-02 | -2.431E-03 | 2.4782E-04 | -1.0503E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.52 | mm | 0.0522 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.04 | mm | 0.0643 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -34.76 | mm | 0.278 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.95 | mm | 0.0716 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.84 | mm | 0.151 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.02 | mm | 0.0482 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
