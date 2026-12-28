# Miniature camera lens, 5 elements, 4.23 mm, f/2.52

- lens: US8456757B2/table-13
- source: US8456757B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: 2.52
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.23 mm at f/2.52, with a
half field of 34.1 degrees.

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
- Half field: 34.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.217 | air | stop |
| 2 | 1.57505 | 0.627 | 1.544 / 55.9 | element 1, asphere |
| 3 | -12.2308 | 0.1 | air | asphere |
| 4 | 14.7059 | 0.265 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.80923 | 0.244 | air | asphere |
| 6 | 3.0484 | 0.276 | 1.634 / 23.8 | element 3, asphere |
| 7 | 3.6149 | 0.525 | air | asphere |
| 8 | -7.5733 | 1.05 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.04286 | 0.419 | air | asphere |
| 10 | -1.0135 | 0.32 | 1.544 / 55.9 | element 5, asphere |
| 11 | -15.528 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.284 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.565475 | 2.32351E-02 | 2.85015E-02 | -3.10285E-02 | 4.86893E-02 | -3.59765E-02 | 3.26164E-03 |
| 3 | -1 | 1.34557E-01 | -1.28051E-01 | 5.85884E-02 | -9.57932E-02 | 7.06223E-02 | -3.8381E-02 |
| 4 | -90 | 1.06961E-01 | -1.40594E-01 | 2.66714E-02 | -9.55417E-02 | 7.51827E-02 | -2.38276E-02 |
| 5 | -10.4714 | 1.86674E-01 | -1.24335E-01 | 5.69635E-02 | 5.97039E-03 | -3.57068E-02 | 4.00795E-02 |
| 6 | -43.3121 | 4.69114E-02 | -9.99646E-02 | 9.72164E-02 | -1.68423E-02 | -8.05848E-03 | 1.6503E-04 |
| 7 | -46.3235 | 1.28324E-02 | -4.36522E-03 | -2.442E-02 | 2.38416E-02 | 1.2677E-02 | -1.01834E-02 |
| 8 | 14.4798 | -9.77702E-02 | 5.82959E-02 | 2.98358E-03 | -1.43213E-02 | 8.86338E-04 | 1.40737E-03 |
| 9 | -0.841292 | 8.9097E-02 | -3.941E-02 | 3.59292E-02 | -8.80877E-03 | -2.46154E-06 | 1.18587E-04 |
| 10 | -2.37959 | 8.96719E-02 | -3.38498E-02 | 7.13487E-03 | -7.16485E-04 | 1.69567E-05 | 1.25119E-06 |
| 11 | -1 | 2.79255E-02 | -2.08348E-02 | 4.14541E-03 | -3.26433E-04 | -2.55539E-05 | 4.56094E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.0169 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.61 | mm | 0.0209 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.28 | mm | 0.0262 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 25.8 | mm | 0.206 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.01 | mm | 0.0161 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
