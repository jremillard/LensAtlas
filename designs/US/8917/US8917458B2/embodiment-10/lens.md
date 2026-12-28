# Miniature camera lens, 5 elements, 3.27 mm, f/2.65

- lens: US8917458B2/embodiment-10
- source: US8917458B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.27
- f_number: 2.65
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.27 mm at f/2.65, with a
half field of 34.1 degrees.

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
- Half field: 34.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.66174 | 0.406 | 1.544 / 55.9 | element 1, asphere |
| 2 | -30.9215 | 0.07 | air | asphere |
| 3 | infinity | 0.283 | air | stop |
| 4 | 3.8911 | 0.294 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.73113 | 0.272 | air | asphere |
| 6 | 2.67636 | 0.288 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.27614 | 0.114 | air | asphere |
| 8 | 2.46925 | 0.891 | 1.53 / 55.8 | element 4, asphere |
| 9 | -1.83587 | 0.365 | air | asphere |
| 10 | 1.70808 | 0.416 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.78846 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -20 | 1.12742E-01 | -1.7953E-01 | 1.88315E-01 | -1.85499E-01 | 3.453E-02 | -2.45455E-02 |
| 2 | -1 | -7.58001E-02 | 7.06315E-03 | -7.17476E-02 | 4.40269E-02 | -8.40747E-02 | 1.78184E-03 |
| 4 | -8.41642 | -3.00531E-01 | 1.78154E-02 | 1.82275E-01 | -7.52618E-01 | 8.26279E-01 | -3.89752E-01 |
| 5 | -10.0165 | -1.10237E-01 | -1.21413E-01 | 2.15304E-01 | -4.49481E-01 | 3.17005E-01 | -6.83779E-02 |
| 6 | 2.24021 | -2.04733E-01 | 8.2042E-03 | 2.39639E-01 | -4.66546E-01 | 2.12429E-01 | 2.16926E-02 |
| 7 | -14.7667 | -1.89861E-01 | -9.79423E-02 | 1.12647E-01 | -6.73729E-02 | 4.53944E-02 | 1.51303E-03 |
| 8 | -0.604697 | -6.66878E-02 | 3.64267E-02 | -2.05972E-01 | 3.11425E-01 | -1.69347E-01 | 3.13273E-02 |
| 9 | -4.26437 | 4.8396E-04 | 1.56156E-01 | -1.25587E-01 | 6.56187E-02 | -1.7798E-02 | 1.32205E-03 |
| 10 | -18.7634 | -2.4189E-01 | 2.42464E-02 | 4.79167E-02 | -1.34192E-02 | -4.97935E-03 | 1.6971E-03 |
| 11 | -3.98552 | -1.66482E-01 | 7.04382E-02 | -1.90784E-02 | 2.11169E-03 | 5.79001E-05 | -3.34137E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.27 | mm | 0.0131 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.52 | mm | 0.0362 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.07 | mm | 0.0406 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -37.48 | mm | 0.3 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.14 | mm | 0.0171 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.2 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
