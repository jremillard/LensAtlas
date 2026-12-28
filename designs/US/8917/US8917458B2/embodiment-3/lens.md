# Miniature camera lens, 5 elements, 3.41 mm, f/2

- lens: US8917458B2/embodiment-3
- source: US8917458B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.41
- f_number: 2
- half_field_deg: 33.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.41 mm at f/2, with a
half field of 33.2 degrees.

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
- Half field: 33.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.206 | air | stop |
| 2 | 1.76711 | 0.497 | 1.544 / 55.9 | element 1, asphere |
| 3 | 16.1276 | 0.186 | air | asphere |
| 4 | 4.7982 | 0.255 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.995 | 0.194 | air | asphere |
| 6 | 2.64326 | 0.266 | 1.64 / 23.3 | element 3, asphere |
| 7 | 1.78809 | 0.095 | air | asphere |
| 8 | 2.85169 | 1.546 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.86842 | 0.236 | air | asphere |
| 10 | -4.7569 | 0.285 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.91108 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.207 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -8.99146 | 2.07463E-01 | -1.95226E-01 | 2.04221E-01 | -1.31534E-01 | 3.40733E-02 | -2.44759E-02 |
| 3 | -1 | -2.90378E-02 | -7.05418E-03 | -4.38447E-02 | 6.4738E-02 | -8.40712E-02 | 1.78456E-03 |
| 4 | -1 | -1.28987E-01 | -7.93644E-02 | 2.62577E-01 | -6.9641E-01 | 8.26478E-01 | -3.8975E-01 |
| 5 | -3.52967 | -5.30984E-02 | -7.24302E-02 | 1.91323E-01 | -4.24136E-01 | 3.70307E-01 | -1.45054E-01 |
| 6 | 1.96164 | -1.98194E-01 | -4.86147E-02 | 3.02218E-01 | -4.16169E-01 | 1.51188E-01 | -1.12642E-02 |
| 7 | -7.45875 | -1.03896E-01 | -5.98577E-02 | 1.1641E-01 | -7.51796E-02 | 4.55399E-02 | -9.59723E-03 |
| 8 | -0.766386 | -6.45247E-02 | 3.76553E-02 | -2.10023E-01 | 3.0725E-01 | -1.695E-01 | 3.27831E-02 |
| 9 | -4.61622 | -1.04995E-01 | 1.2607E-01 | -1.29933E-01 | 6.59514E-02 | -1.67417E-02 | 1.50576E-03 |
| 10 | 0.904069 | -6.95815E-02 | -5.68426E-02 | 2.77408E-02 | -1.08167E-02 | -1.92143E-03 | 1.87551E-03 |
| 11 | -6.69453 | -9.24872E-02 | 3.13517E-02 | -1.12843E-02 | 2.04843E-03 | -1.6744E-04 | 1.61338E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.41 | mm | 0.0136 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.53 | mm | 0.0442 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.83 | mm | 0.0786 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.46 | mm | 0.0117 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.41 | mm | 0.0113 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
