# Miniature camera lens, 6 elements, 2.94 mm, f/2.5

- lens: US9488802B2/embodiment-3
- source: US9488802B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.94
- f_number: 2.5
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens system".
It has 6 elements and 12 aspheric surfaces. The focal length is 2.94 mm at f/2.5, with a half field
of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.066 | air | stop |
| 2 | 2.019 | 0.32 | 1.535 / 56.3 | element 1, asphere |
| 3 | 2.295 | 0.086 | air | asphere |
| 4 | 1.639 | 0.292 | 1.535 / 56.3 | element 2, asphere |
| 5 | 2.303 | 0.172 | air | asphere |
| 6 | 4.268 | 0.535 | 1.535 / 56.3 | element 3, asphere |
| 7 | -3.649 | 0.261 | air | asphere |
| 8 | -0.757 | 0.318 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.458 | 0.036 | air | asphere |
| 10 | 2.425 | 0.954 | 1.535 / 56.3 | element 5, asphere |
| 11 | -0.781 | 0.146 | air | asphere |
| 12 | -95.114 | 0.232 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.648 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.0326 | -1.5699E-02 | 2.8981E-01 | -1.0018E+00 | 7.8263E-01 | 2.0282E+00 | -3.6199E+00 |
| 3 | -20 | -1.3917E-01 | 1.1866E-01 | 9.6562E-03 | -1.3584E+00 | 9.367E-01 | -3.4243E-01 |
| 4 | -7.3636 | -2.8035E-01 | 4.6914E-01 | -1.1926E+00 | 9.1184E-01 | -1.1254E-01 | -1.9141E+00 |
| 5 | -4.6612 | -2.8429E-01 | 2.0186E-01 | -2.6611E-01 | 1.3883E-01 | -2.6507E-01 | 1.5258E-01 |
| 6 | -19.78 | -1.8369E-01 | -8.7536E-02 | 1.0439E-01 | -1.2512E-01 | -9.856E-02 | 1.577E-01 |
| 7 | 5.1915 | -7.1229E-02 | -1.7794E-01 | 5.4391E-02 | 1.0047E-02 | 3.8337E-03 | -5.9692E-05 |
| 8 | -1.6939 | 3.4912E-01 | -8.8791E-01 | 1.1331E+00 | -9.2398E-01 | 5.8827E-01 | -1.9567E-01 |
| 9 | -2.377 | 1.4501E-01 | -2.7334E-01 | 3.2261E-01 | -2.4985E-01 | 1.2856E-01 | -2.9324E-02 |
| 10 | -5.0705 | -1.6952E-01 | 1.6077E-01 | -9.3525E-02 | 1.4659E-02 | 9.9787E-04 | 1.1209E-04 |
| 11 | -5.922 | -2.8865E-02 | -2.848E-02 | 1.022E-01 | -8.4239E-02 | 2.6674E-02 | -2.7428E-03 |
| 12 | -1 | -1.4085E-01 | 3.7043E-02 | -6.5169E-03 | 4.1222E-04 | 2.0903E-04 | -3.1115E-06 |
| 13 | -5.78 | -7.5701E-02 | 2.1023E-02 | -5.8861E-03 | 1.0882E-03 | -9.7933E-05 | 1.8267E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94 | mm | 0.0118 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 22.35 | mm | 0.179 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.22 | mm | 0.0738 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.77 | mm | 0.0302 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.95 | mm | 0.0236 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.23 | mm | 0.00984 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
