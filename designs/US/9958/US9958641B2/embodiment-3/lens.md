# Miniature camera lens, 4 elements, 3.38 mm, f/1

- lens: US9958641B2/embodiment-3
- source: US9958641B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- f_number: 1
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 3.38 mm at
f/1, with a half field of 37.5 degrees.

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
- Half field: 37.4984 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.76523035 | 4.784 | 1.565 / 58 | element 1, asphere |
| 2 | 3.897367792 | 15.807 | air | asphere |
| 3 | infinity | -0.879 | air | stop |
| 4 | 7.126055808 | 5.979 | 1.565 / 58 | element 2, asphere |
| 5 | -6.802855023 | 0.05 | air | asphere |
| 6 | 6.670417053 | 2.489 | 1.565 / 58 | element 3, asphere |
| 7 | -6.513825093 | 0.074 | air | asphere |
| 8 | -4.973689449 | 3.07 | 1.661 / 20.4 | element 4, asphere |
| 9 | 15.58116466 | 0.45 | air | asphere |
| 10 | infinity | 0.85 | 1.517 / 64.13 |  |
| 11 | infinity | 0.577 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.3478078 | 6.494523E-05 | -1.398242E-06 | 3.992733E-08 | -3.401221E-10 |
| 2 | -1.027098 | 1.649261E-03 | 2.168277E-05 | 2.002647E-07 | 9.606331E-08 |
| 4 | 0.06999876 | -4.565849E-04 | -1.952807E-05 | 3.868102E-07 | -3.447688E-08 |
| 5 | -2.548024 | 1.471902E-04 | -4.299375E-05 | 2.917163E-06 | -7.07723E-08 |
| 6 | -4.710817 | 7.707558E-04 | -1.205195E-04 | -8.300287E-06 | 5.25771E-07 |
| 7 | -4.847408 | -5.351266E-04 | 9.77722E-06 | -5.936044E-06 | 2.881147E-07 |
| 8 | -7.323635 | 2.098474E-03 | -9.231357E-05 | 3.058575E-06 | -1.312267E-07 |
| 9 | 15.53616 | 1.182229E-02 | -5.221428E-04 | 4.642373E-05 | -6.683008E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3798 | mm | 0.0135 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -13.181938 | mm | 0.105 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.27 | mm | 0.0582 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.24 | mm | 0.0499 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.34 | mm | 0.0427 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element4` (calculated -5.38378): patent's element focal length is at the 555
  nm reference; the printed index 1.661 is the d-line value.
