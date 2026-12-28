# Miniature camera lens, 6 elements, 6.61 mm, f/2.7

- lens: US11137577B2/embodiment-3
- source: US11137577B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.61
- f_number: 2.7
- half_field_deg: 23.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 6.61 mm at f/2.7, with a half field of 23.8 degrees.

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
- Half field: 23.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.612 | air | stop |
| 2 | 1.567 | 0.898 | 1.56 / 57 | element 1, asphere |
| 3 | 8.426 | 0.217 | air | asphere |
| 4 | 11.875 | 0.177 | 1.66 / 20.4 | element 2, asphere |
| 5 | 3.321 | 0.32 | air | asphere |
| 6 | -43.29 | 0.306 | 1.639 / 23.3 | element 3, asphere |
| 7 | 70.253 | 1.516 | air | asphere |
| 8 | -7.256 | 0.44 | 1.534 / 55.9 | element 4, asphere |
| 9 | 2.87 | 0.152 | air | asphere |
| 10 | 7.308 | 0.654 | 1.669 / 19.4 | element 5, asphere |
| 11 | -103.093 | 0.039 | air | asphere |
| 12 | 158.904 | 0.43 | 1.544 / 56 | element 6, asphere |
| 13 | -20.849 | 0.196 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 |  |
| 15 | infinity | 0.498 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1387 | 6.3682E-03 | 1.1379E-03 | 7.0029E-03 | -4.9569E-03 | 3.0629E-03 | 0 | 0 |
| 3 | 34.372 | 3.3344E-03 | -4.4911E-02 | 1.7704E-01 | -2.2929E-01 | 1.4307E-01 | -3.9067E-02 | 0 |
| 4 | 89.631 | -6.3921E-02 | 1.0621E-02 | 5.482E-01 | -1.0156E+00 | 7.2505E-01 | -2.0514E-01 | 0 |
| 5 | -3.7776 | -4.9805E-02 | 1.2514E-01 | 3.9811E-01 | -5.9215E-01 | 2.387E-01 | 0 | 0 |
| 6 | -99 | 1.1712E-02 | -1.9049E-03 | 4.3199E-01 | -6.7279E-01 | 4.5896E-01 | -1.2854E-01 | 0 |
| 7 | 90 | 5.4184E-02 | 5.354E-02 | 9.1157E-02 | -1.4234E-01 | 9.3603E-02 | -2.952E-02 | 0 |
| 8 | 11.642 | -9.8698E-02 | -1.0717E-02 | 4.4529E-02 | -2.0254E-02 | -2.3607E-03 | 3.4047E-03 | -5.5586E-04 |
| 9 | -1.1783 | -1.7414E-01 | 1.0901E-01 | -5.2181E-02 | 1.4468E-02 | -2.1867E-03 | 1.5315E-04 | -3.02E-06 |
| 10 | -50.593 | -1.1945E-01 | 1.4259E-01 | -9.2291E-02 | 3.2323E-02 | -6.3114E-03 | 6.5624E-04 | -2.8936E-05 |
| 11 | -99 | -8.561E-02 | 7.0227E-02 | -3.2433E-02 | 7.4634E-03 | -7.9867E-04 | 2.7265E-05 | 5.4325E-07 |
| 12 | -99 | -3.17E-02 | 6.9423E-03 | -9.9831E-04 | 6.5041E-05 | 0 | 0 | 0 |
| 13 | 49.861 | -4.4525E-02 | 1.4625E-02 | -2.2955E-03 | 1.2975E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.61 | mm | 0.0264 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.28 | mm | 0.0262 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.04 | mm | 0.0563 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -41.89 | mm | 0.335 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.8 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.22 | mm | 0.0818 | printed | TABLE-US-00008 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 33.91 | mm | 0.271 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
