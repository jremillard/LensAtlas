# Miniature camera lens, 6 elements, 4.82 mm, f/2.2

- lens: US9019635B2/embodiment-8
- source: US9019635B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.82
- f_number: 2.2
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens assembly
and optical imaging device". It has 6 elements and 12 aspheric surfaces. The focal length is 4.82 mm
at f/2.2, with a half field of 36.2 degrees.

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
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.307 | air | stop |
| 2 | 1.931 | 0.857 | 1.544 / 55.9 | element 1, asphere |
| 3 | -9.074 | 0.1 | air | asphere |
| 4 | -24.32 | 0.215 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.82 | 0.508 | air | asphere |
| 6 | 11.493 | 0.385 | 1.64 / 23.3 | element 3, asphere |
| 7 | -7.008 | 0.182 | air | asphere |
| 8 | -1.51 | 0.51 | 1.633 / 23.4 | element 4, asphere |
| 9 | -3.761 | 0.12 | air | asphere |
| 10 | 4.555 | 0.757 | 1.544 / 55.9 | element 5, asphere |
| 11 | -2.165 | 0.55 | air | asphere |
| 12 | -1.531 | 0.446 | 1.53 / 55.8 | element 6, asphere |
| 13 | 17.178 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.076843 | -6.377E-03 | -6.4385E-03 | 8.0328E-03 | -2.2354E-02 | 1.6882E-02 | -6.0261E-03 |
| 3 | -30 | -7.3492E-03 | 1.5997E-02 | -8.7482E-03 | -3.8549E-02 | 3.7636E-02 | -1.1275E-02 |
| 4 | -30 | -2.4665E-02 | 1.2199E-01 | -1.0174E-01 | 1.8164E-02 | 2.5198E-02 | -1.0187E-02 |
| 5 | -12.415 | -1.5345E-02 | 9.0659E-02 | -5.7983E-02 | 2.1898E-02 | -7.4282E-03 | 7.0223E-03 |
| 6 | -1 | -1.0041E-01 | -5.4755E-02 | 1.2138E-02 | 8.2498E-03 | -1.8062E-02 | 1.4723E-02 |
| 7 | -1 | 2.3594E-03 | -7.4969E-02 | 2.0524E-02 | -5.8318E-04 | -4.6315E-03 | 4.4264E-03 |
| 8 | -2.1873 | 2.1577E-01 | -1.9208E-01 | 1.3085E-01 | -7.5841E-02 | 2.7181E-02 | -4.3228E-03 |
| 9 | 1.4498 | 8.2386E-02 | -6.5337E-02 | 4.6054E-02 | -1.9975E-02 | 4.6953E-03 | -4.4573E-04 |
| 10 | -1 | -1.0546E-01 | 4.3801E-02 | -1.591E-02 | 3.27E-03 | -1.2235E-04 | -2.819E-05 |
| 11 | -1.7081 | -7.1294E-03 | 1.3456E-03 | 9.7951E-03 | -4.3804E-03 | 7.5005E-04 | -4.7924E-05 |
| 12 | -2.129 | 1.0927E-02 | 5.2881E-03 | -1.048E-03 | 2.8363E-05 | 7.2871E-06 | -5.1342E-07 |
| 13 | 19.206 | -9.9162E-03 | 8.078E-04 | -4.2269E-04 | 7.5943E-05 | -6.7057E-06 | 2.3001E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.82 | mm | 0.0193 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.19 | mm | 0.0415 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.86 | mm | 0.0549 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.37 | mm | 0.035 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.81 | mm | 0.0225 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.63 | mm | 0.021 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
