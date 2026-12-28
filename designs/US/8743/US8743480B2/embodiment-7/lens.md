# Wide-angle lens, 5 elements, 2.13 mm, f/2.5

- lens: US8743480B2/embodiment-7
- source: US8743480B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.13
- f_number: 2.5
- half_field_deg: 51.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.13 mm at f/2.5, with a
half field of 51.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.761 | 0.642 | 1.535 / 56.3 | element 1, asphere |
| 2 | -2.735 | 0.525 | air | asphere |
| 3 | -2.569 | 0.252 | 1.535 / 56.3 | element 2, asphere |
| 4 | -3.855 | -0.029 | air | asphere |
| 5 | infinity | 0.175 | air | stop |
| 6 | 3.654 | 1.129 | 1.542 / 62.9 | element 3, asphere |
| 7 | -1.012 | 0.497 | air | asphere |
| 8 | -0.471 | 0.362 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.343 | 0.095 | air | asphere |
| 10 | 0.768 | 0.736 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.739 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -16.329 | 2.5177E-02 | -2.9E-03 | -5.9233E-05 | 2.063E-04 | -3.9178E-05 | 2.7636E-06 | 0 |
| 2 | -19.966 | 4.4876E-02 | -1.8E-02 | 1.1067E-02 | -4.7106E-03 | 1.3516E-03 | -1.6795E-04 | 0 |
| 3 | 3 | -7.3885E-02 | -1.854E-01 | 1.4276E+00 | -4.3439E+00 | 8.5483E+00 | -7.7488E+00 | 0 |
| 4 | 4.9978 | -3.594E-01 | 1.2342E-01 | 2.1539E+00 | -4.2357E+00 | 2.2421E-01 | -3.1319E-08 | 0 |
| 6 | -2.281 | -4.07E-01 | 6.4067E-01 | -2.1794E+00 | 2.9501E+00 | 3.9027E+00 | -7.9339E+00 | 0 |
| 7 | -5.7057 | -5.9707E-01 | 7.5347E-01 | -9.3019E-01 | 6.9246E-01 | -3.6312E-01 | 1.2553E-01 | 0 |
| 8 | -3.0635 | -6.105E-01 | 1.7459E+00 | -2.193E+00 | 1.4619E+00 | -4.5017E-01 | 2.8297E-02 | 0 |
| 9 | -0.68194 | -1.4256E-01 | 6.6792E-01 | -6.1363E-01 | 3.1062E-01 | -8.8358E-02 | 1.0791E-02 | 1.4129E-05 |
| 10 | -5.9412 | -8.5025E-03 | -4.5501E-02 | 3.0216E-02 | -1.202E-02 | 2.8239E-03 | -3.2853E-04 | 0 |
| 11 | -0.49205 | -7.4592E-02 | -2.5093E-02 | 2.3219E-02 | -9.1454E-03 | 1.9288E-03 | -2.1655E-04 | 9.9178E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.13 | mm | 0.00852 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 56.39 | mm | 0.451 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.47 | mm | 0.124 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.6 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.35 | mm | 0.0108 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.99 | mm | 0.0159 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
