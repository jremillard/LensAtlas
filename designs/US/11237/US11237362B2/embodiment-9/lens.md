# Wide-angle lens, 4 elements, 0.9 mm, f/1.9

- lens: US11237362B2/embodiment-9
- source: US11237362B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.9
- f_number: 1.9
- half_field_deg: 52.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 0.9 mm at f/1.9, with a half field of 52.5
degrees.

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
- Half field: 52.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.271 | 0.268 | 1.57 / 57 | element 1, asphere |
| 2 | 1.118 | 0.201 | air | asphere |
| 3 | infinity | 0.152 | air | stop |
| 4 | -2.256 | 0.418 | 1.57 / 57 | element 2, asphere |
| 5 | -4.049 | 0.109 | air | asphere |
| 6 | 0.64 | 1.007 | 1.57 / 57 | element 3, asphere |
| 7 | -0.407 | -0.411 | air | asphere |
| 8 | infinity | 0.496 | air |  |
| 9 | -0.256 | 0.25 | 1.7 / 17.5 | element 4, asphere |
| 10 | -0.485 | 0.43 | air | asphere |
| 11 | infinity | 0.11 | 1.517 / 64.2 |  |
| 12 | infinity | 0.418 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -86.28 | 2.1226E+00 | -1.105E+01 | 7.6285E+01 | -4.2838E+02 | 1.7264E+03 | -4.6152E+03 | 7.6984E+03 |
| 2 | 0.029138 | 2.8184E+00 | 5.1123E+01 | -1.3363E+03 | 9.4641E+03 | 2.4177E+05 | -5.8701E+06 | 5.307E+07 |
| 4 | 0.051488 | -7.7556E-01 | 3.1608E+01 | -1.1128E+03 | 2.6832E+04 | -4.1124E+05 | 3.9181E+06 | -2.2342E+07 |
| 5 | 2.1986 | -4.617E+00 | 3.5666E+01 | -2.4626E+02 | 7.3249E+02 | 3.8022E+03 | -4.7441E+04 | 1.998E+05 |
| 6 | -11.207 | 9.3653E-01 | -1.0402E+01 | 7.6095E+01 | -3.8165E+02 | 1.3064E+03 | -2.9706E+03 | 4.2731E+03 |
| 7 | -5.2598 | -2.8455E+00 | 3.5619E+01 | -2.888E+02 | 1.3933E+03 | -4.1221E+03 | 7.5731E+03 | -8.4079E+03 |
| 9 | -2.2837 | 1.3408E-01 | 1.2302E+01 | -1.5162E+02 | 8.87E+02 | -2.952E+03 | 5.8718E+03 | -6.8888E+03 |
| 10 | -1.1872 | 2.1406E+00 | -2.3561E+00 | -1.4883E+01 | 1.2148E+02 | -4.1091E+02 | 7.7281E+02 | -8.4035E+02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -7.1607E+03 | 2.8019E+03 |
| 2 | -2.2002E+08 | 3.4231E+08 |
| 4 | 6.9245E+07 | -8.9048E+07 |
| 5 | -4.0103E+05 | 3.1883E+05 |
| 6 | -3.5076E+03 | 1.2462E+03 |
| 7 | 5.1465E+03 | -1.3274E+03 |
| 9 | 4.3677E+03 | -1.1411E+03 |
| 10 | 4.9504E+02 | -1.2228E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.59 | mm | 0.0127 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.76 | mm | 0.0781 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.67 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.4 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
