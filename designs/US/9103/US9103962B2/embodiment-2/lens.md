# Wide-angle lens, 6 elements, 2.95 mm, f/2.08

- lens: US9103962B2/embodiment-2
- source: US9103962B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: 2.08
- half_field_deg: 46.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Wide-angle optical lens assembly".
It has 6 elements and 10 aspheric surfaces. The focal length is 2.95 mm at f/2.08, with a half field
of 46.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.943 | 0.937 | 1.535 / 56.3 | element 1, asphere |
| 2 | 3 | 2.755 | air | asphere |
| 3 | -1.454 | 0.567 | 1.535 / 56.3 | element 2, asphere |
| 4 | -2.35 | 0.208 | air | asphere |
| 5 | 3.093 | 1.964 | 1.535 / 56.3 | element 3, asphere |
| 6 | -5.208 | -0.104 | air | asphere |
| 7 | infinity | 0.204 | air | stop |
| 8 | 10.801 | 2.89 | 1.62 / 60.3 | element 4 |
| 9 | -3.004 | 0.196 | air |  |
| 10 | -2.041 | 0.752 | 1.634 / 23.8 | element 5, asphere |
| 11 | 24.18 | 0.1 | air | asphere |
| 12 | 3.251 | 1.182 | 1.535 / 56.3 | element 6, asphere |
| 13 | -40.399 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 1.646 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -13.114 | 2.587E-02 | -4.5013E-03 | 5.9642E-04 | -6.091E-05 | 4.1847E-06 | -1.6236E-07 | 2.6386E-09 |
| 2 | 0.020594 | 3.7658E-02 | 2.7157E-03 | -3.559E-03 | 1.2167E-03 | -2.7197E-04 | 3.0544E-05 | -1.2928E-06 |
| 3 | -3.6942 | 1.3446E-02 | -2.7653E-02 | 2.0158E-02 | -7.5893E-03 | 1.6864E-03 | -2.0695E-04 | 1.0595E-05 |
| 4 | -18.191 | -1.8305E-02 | 2.7452E-02 | -2.8489E-02 | 2.2812E-02 | -9.9564E-03 | 2.2767E-03 | -2.1022E-04 |
| 5 | -0.014513 | 3.5552E-02 | -7.4746E-02 | 7.1933E-02 | -4.0021E-02 | 1.3302E-02 | -2.407E-03 | 1.8229E-04 |
| 6 | -39.893 | -2.6587E-02 | 2.2136E-03 | 1.0961E-02 | -9.2717E-03 | 3.6474E-03 | -6.3834E-04 | 3.9974E-05 |
| 10 | -5.4761 | -1.6863E-02 | -1.86E-02 | 1.9876E-02 | -1.1194E-02 | 3.7546E-03 | -6.9102E-04 | 5.4012E-05 |
| 11 | -59.294 | 2.7962E-02 | -2.0594E-02 | 1.0518E-02 | -2.6184E-03 | 3.2358E-04 | -1.7577E-05 | 3.0317E-07 |
| 12 | -12.527 | -7.183E-03 | 6.1848E-03 | -6.7753E-03 | 3.8922E-03 | -1.0588E-03 | 1.4109E-04 | -7.5584E-06 |
| 13 | -0.84574 | -2.072E-02 | 1.1163E-02 | -5.8704E-03 | 1.9576E-03 | -3.761E-04 | 4.2128E-05 | -2.1828E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.15 | mm | 0.0732 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.96 | mm | 0.0317 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.12 | mm | 0.033 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.94 | mm | 0.0235 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.68 | mm | 0.0454 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
