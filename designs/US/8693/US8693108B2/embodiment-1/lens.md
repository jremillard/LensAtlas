# Miniature camera lens, 5 elements, 3.05 mm, f/2.08

- lens: US8693108B2/embodiment-1
- source: US8693108B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.05
- f_number: 2.08
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.05 mm at f/2.08, with a half field
of 36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.167 | air | stop |
| 2 | 1.38 | 0.546 | 1.544 / 55.9 | element 1, asphere |
| 3 | 12.848 | 0.286 | air | asphere |
| 4 | -1.297 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | -2.162 | 0.084 | air | asphere |
| 6 | 4.544 | 0.288 | 1.544 / 55.9 | element 3, asphere |
| 7 | -11.174 | 0.332 | air | asphere |
| 8 | -1.097 | 0.431 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.613 | 0.05 | air | asphere |
| 10 | 2.704 | 0.34 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.647 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.574 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.5581 | 2.1067E-02 | 2.9801E-01 | -1.4966E+00 | 3.2824E+00 | -3.9033E+00 | 1.3267E+00 |
| 3 | -1 | -1.1436E-01 | -2.8108E-01 | 2.9404E-01 | -1.4515E+00 | 2.2487E+00 | -1.1185E+00 |
| 4 | -0.82427 | 5.6892E-03 | -4.6768E-02 | -1.6276E-01 | 4.7369E-01 | 7.0419E-01 | -7.7139E-01 |
| 5 | -6.7383 | -9.4431E-02 | 5.2893E-01 | -6.9849E-01 | -8.0922E-02 | 1.7227E+00 | -1.2315E+00 |
| 6 | -62.245 | -1.9839E-01 | 4.8043E-01 | -1.8548E+00 | 4.4602E+00 | -7.1276E+00 | 4.1872E+00 |
| 7 | 3.0784 | -1.2848E-01 | -3.6178E-01 | 1.2863E+00 | -1.8517E+00 | 8.8016E-01 | 6.6497E-02 |
| 8 | -0.9781 | -4.7791E-03 | -3.9352E-01 | 5.1041E-01 | 9.5223E-01 | -1.4846E+00 | 5.2086E-01 |
| 9 | -3.785 | -3.801E-01 | 5.6431E-01 | -9.592E-01 | 1.3929E+00 | -9.0378E-01 | 2.0452E-01 |
| 10 | -51.581 | -1.4061E-01 | -2.9689E-02 | 9.4657E-02 | -8.6722E-02 | 3.4881E-02 | -4.9295E-03 |
| 11 | -6.4445 | -1.8372E-01 | 1.2977E-01 | -8.3267E-02 | 3.2467E-02 | -7.1878E-03 | 6.6487E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.05 | mm | 0.0122 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.69 | mm | 0.0455 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.97 | mm | 0.0478 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.94 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.69 | mm | 0.0135 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
