# Miniature camera lens, 6 elements, 4.45 mm, f/2

- lens: US8879166B2/embodiment-6
- source: US8879166B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.45
- f_number: 2
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.45 mm at f/2, with a
half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.972 | 0.685 | 1.566 / 61.1 | element 1, asphere |
| 2 | 13.973 | 0.035 | air | asphere |
| 3 | infinity | 0.132 | air | stop |
| 4 | -4.954 | 0.265 | 1.65 / 21.4 | element 2, asphere |
| 5 | -20 | 0.156 | air | asphere |
| 6 | 2.969 | 0.279 | 1.65 / 21.4 | element 3, asphere |
| 7 | 2.662 | 0.26 | air | asphere |
| 8 | 11.724 | 0.554 | 1.544 / 55.9 | element 4, asphere |
| 9 | -17.578 | 0.425 | air | asphere |
| 10 | -6.177 | 0.607 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.441 | 0.232 | air | asphere |
| 12 | -4.559 | 0.758 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.741 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.409 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.986 | 1.037E-01 | -6.5821E-02 | 3.6281E-02 | -1.5255E-02 | -3.8536E-04 | 1.0184E-03 |
| 2 | -1 | -3.6951E-02 | -4.8521E-03 | 1.9737E-03 | 6.4495E-03 | -5.2183E-03 | 1.2044E-03 |
| 4 | -15.482 | 3.6097E-02 | -2.1927E-02 | 3.919E-02 | -3.5148E-02 | 2.2369E-02 | -7.1444E-03 |
| 5 | -1 | 3.6759E-02 | 9.7551E-04 | -1.347E-02 | 1.3672E-03 | -7.6603E-03 | 8.8689E-04 |
| 6 | 3 | -1.494E-01 | 6.9291E-03 | -4.0432E-02 | 3.3276E-02 | -4.0941E-02 | 1.8041E-02 |
| 7 | 0.30193 | -1.0719E-01 | 4.8847E-04 | 2.6956E-03 | -1.4324E-03 | -1.0315E-03 | 3.796E-03 |
| 8 | -1 | -4.0591E-02 | -1.6386E-03 | 3.0118E-03 | -1.6669E-03 | 3.9392E-03 | -1.0294E-03 |
| 9 | 0.7323 | -3.8236E-02 | -1.6766E-02 | 1.5516E-03 | 1.9172E-03 | 7.7495E-05 | 2.5274E-04 |
| 10 | 3 | 5.977E-03 | -3.8209E-03 | -3.7313E-02 | 2.5595E-02 | -1.0879E-02 | 2.136E-03 |
| 11 | -5.2011 | -4.0899E-02 | 4.1827E-02 | -3.0146E-02 | 7.8065E-03 | -2.1073E-04 | -1.121E-04 |
| 12 | 0.74867 | -4.3803E-02 | -2.1488E-03 | 6.9975E-03 | -1.7421E-03 | 1.539E-04 | -2.2086E-06 |
| 13 | -9.1033 | -3.981E-02 | 1.0186E-02 | -2.043E-03 | 2.4134E-04 | -1.6903E-05 | 5.5703E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0178 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.98 | mm | 0.0318 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.21 | mm | 0.0817 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -61.92 | mm | 0.495 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.01 | mm | 0.104 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.26 | mm | 0.0181 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
