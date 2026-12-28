# Miniature camera lens, 7 elements, 8.499 mm, f/1.6

- lens: US10838169B2/embodiment-2
- source: US10838169B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.499
- f_number: 1.6
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co. Ltd. from the patent "Optical
image capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 8.499 mm at
f/1.6, with a half field of 15 degrees.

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
- Half field: 14.9992 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.361 | air | stop |
| 2 | 6.447698007 | 1 | 1.544 / 56.09 | element 1, asphere |
| 3 | 22.18945545 | 0.1 | air | asphere |
| 4 | 3.483665121 | 1 | 1.544 / 56.09 | element 2, asphere |
| 5 | 7.954302526 | 0.025 | air | asphere |
| 6 | 5.66931248 | 1 | 1.544 / 56.09 | element 3, asphere |
| 7 | 37.20035686 | 0.1 | air | asphere |
| 8 | -8.66067349 | 0.716 | 1.661 / 20.39 | element 4, asphere |
| 9 | 3.60174356 | 0.736 | air | asphere |
| 10 | 2.350844049 | 0.371 | 1.661 / 20.39 | element 5, asphere |
| 11 | 3.097492638 | 1.219 | air | asphere |
| 12 | 2.132520879 | 0.241 | 1.515 / 56.55 | element 6, asphere |
| 13 | 2.109859867 | 0.923 | air | asphere |
| 14 | 17.78119025 | 0.772 | 1.661 / 20.39 | element 7, asphere |
| 15 | 7.877909093 | 0.121 | air | asphere |
| 16 | infinity | 0.175 | 1.517 / 64.2 |  |
| 17 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -5.535603 | 1.554436E-03 | 2.678979E-04 | -9.432729E-05 | 1.707594E-06 |
| 3 | -55.53215 | -4.563755E-03 | -3.506708E-04 | 4.19019E-05 | -2.955195E-06 |
| 4 | -5.237161 | 1.772811E-02 | -4.204303E-03 | 1.874538E-04 | 9.726853E-06 |
| 5 | 6.325933 | 4.430733E-02 | -1.85623E-02 | 2.496466E-03 | -1.261762E-04 |
| 6 | -4.844017 | 2.910324E-02 | -1.437141E-02 | 2.683052E-03 | -1.90922E-04 |
| 7 | -60.64212 | -1.612181E-02 | 8.147418E-03 | -2.213949E-03 | 2.294538E-04 |
| 8 | -84.15886 | 3.128972E-03 | 4.925738E-03 | -2.395915E-03 | 3.116642E-04 |
| 9 | -1.976129 | 2.578747E-03 | 5.64901E-03 | -3.903506E-03 | 6.089203E-04 |
| 10 | -5.144034 | -1.951443E-02 | 6.242894E-03 | -1.980777E-04 | 2.732812E-05 |
| 11 | -12.0954 | -1.433206E-02 | 6.090989E-03 | 4.844492E-04 | 2.865964E-04 |
| 12 | -6.87832 | 2.06384E-02 | -2.807821E-02 | 8.270586E-03 | -7.500485E-04 |
| 13 | -5.850466 | 2.216475E-02 | -1.950083E-02 | 5.260753E-03 | -4.730056E-04 |
| 14 | -10.73856 | -4.455157E-02 | 1.956719E-02 | -4.609317E-03 | 3.642591E-04 |
| 15 | -25.65493 | -5.064972E-02 | 1.457645E-02 | -2.868019E-03 | 1.932998E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.4991 | mm | 0.034 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 16.285 | mm | 0.13 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.524 | mm | 0.0842 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.118 | mm | 0.0969 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.728 | mm | 0.0298 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.202 | mm | 0.0976 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 146.348 | mm | 1.17 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -21.896 | mm | 0.175 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element4` (calculated -3.76107), `f_element5` (calculated 12.3184),
  `f_element7` (calculated -22.084): element focal lengths are at the 555 nm reference wavelength;
  indices are d-line values (about 1% for the n=1.661 elements).
