# Telephoto lens, 6 elements, 13.85 mm, f/2.9

- lens: US11391919B2/embodiment-3
- source: US11391919B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.85
- f_number: 2.9
- half_field_deg: 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 13.85 mm at f/2.9, with a half field of 10.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.031 | air |  |
| 2 | 3.372 | 1.645 | 1.613 / 59 | element 1, asphere |
| 3 | 75.663 | 0.035 | air | asphere |
| 4 | 107.277 | 0.458 | 1.634 / 23.8 | element 2, asphere |
| 5 | 10.271 | 0.161 | air | asphere |
| 6 | 3.928 | 0.25 | 1.774 / 47.2 | element 3, asphere |
| 7 | 2.679 | 0.41 | air | asphere |
| 8 | infinity | 0.262 | air | stop |
| 9 | -6.55 | 0.968 | 1.544 / 56 | element 4, asphere |
| 10 | -2.937 | 0.05 | air | asphere |
| 11 | 79.435 | 0.815 | 1.639 / 23.5 | element 5, asphere |
| 12 | 3.215 | 0.239 | air | asphere |
| 13 | infinity | -0.072 | air |  |
| 14 | 8.294 | 1.539 | 1.72 / 12.5 | element 6, asphere |
| 15 | 31.679 | 3 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 3.396 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.52023 | 1.1772E-03 | 7.455E-05 | 1.4877E-04 | -4.5612E-05 | 8.3861E-06 | -7.4737E-07 | 2.7295E-08 |
| 3 | -99 | 8.0805E-03 | -4.875E-03 | 2.1538E-03 | -5.6827E-04 | 1.1681E-04 | -1.7019E-05 | 1.0969E-06 |
| 4 | -99 | 4.2534E-02 | -2.2836E-02 | 5.3642E-03 | -3.321E-04 | -8.7201E-05 | 1.5194E-05 | -5.9974E-07 |
| 5 | 21.649 | 4.9029E-02 | -2.5336E-02 | -3.8443E-03 | 6.9874E-03 | -2.5488E-03 | 4.1099E-04 | -2.5774E-05 |
| 6 | -17.611 | -4.5738E-02 | 1.7767E-02 | -3.542E-03 | 9.4127E-04 | -3.4803E-04 | 6.6393E-05 | -4.6964E-06 |
| 7 | -8.8961 | -4.7724E-02 | 3.0675E-02 | -4.4158E-03 | -1.4838E-03 | 6.8866E-04 | -8.1213E-05 | 0 |
| 9 | -53.414 | 2.0744E-02 | 7.1985E-03 | -4.774E-03 | 1.2851E-03 | -8.9039E-05 | 0 | 0 |
| 10 | -9.971 | 1.3593E-02 | 1.7727E-03 | -4.328E-03 | 1.0317E-03 | -6.714E-06 | 0 | 0 |
| 11 | 90 | -3.7042E-02 | 4.9284E-03 | 2.3015E-03 | -4.474E-03 | 1.7968E-03 | -2.325E-04 | 0 |
| 12 | 1.6017 | -8.2884E-02 | 2.5447E-02 | 2.17E-03 | -7.7175E-03 | 3.0124E-03 | -3.9008E-04 | 0 |
| 14 | 10.39 | -7.7133E-03 | -1.0074E-02 | 1.6115E-02 | -1.0245E-02 | 2.9815E-03 | -3.3216E-04 | 0 |
| 15 | -39.097 | -5.3806E-04 | -1.461E-03 | 7.497E-04 | -2.2719E-04 | -2.0004E-06 | 1.618E-05 | -2.5686E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.85 | mm | 0.0554 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.71 | mm | 0.0457 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.95 | mm | 0.144 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.93 | mm | 0.0954 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.94 | mm | 0.0715 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.27 | mm | 0.0422 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 15.19 | mm | 0.122 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
