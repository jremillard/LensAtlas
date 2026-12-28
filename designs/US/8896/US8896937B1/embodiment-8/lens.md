# Miniature camera lens, 4 elements, 1.51 mm, f/2.35

- lens: US8896937B1/embodiment-8
- source: US8896937B1
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.51
- f_number: 2.35
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens assembly
and image capturing device". It has 4 elements and 8 aspheric surfaces. The focal length is 1.51 mm
at f/2.35, with a half field of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.031 | 0.258 | 1.544 / 55.9 | element 1, asphere |
| 2 | -6.3 | -0.014 | air | asphere |
| 3 | infinity | 0.215 | air | stop |
| 4 | -1.072 | 0.2 | 1.633 / 23.4 | element 2, asphere |
| 5 | -3.587 | 0.053 | air | asphere |
| 6 | -1.541 | 0.381 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.432 | 0.04 | air | asphere |
| 8 | 0.777 | 0.21 | 1.535 / 55.7 | element 4, asphere |
| 9 | 0.35 | 0.5 | air | asphere |
| 10 | infinity | 0.175 | 1.517 / 64.2 |  |
| 11 | infinity | 0.184 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.8929 | -3.9221E-01 | -1.4526E+01 | 2.4728E+02 | -2.98E+03 | 1.8477E+04 | -6.1904E+04 | 8.4366E+04 |
| 2 | -27.069 | -5.9912E-01 | -3.2788E+01 | 9.7816E+02 | -1.7928E+04 | 1.8115E+05 | -9.5446E+05 | 2.0654E+06 |
| 4 | -10.947 | -3.3267E+00 | 2.8544E+01 | -6.0808E+02 | 6.4802E+03 | -3.2936E+04 | 8.1689E+04 | -7.9096E+04 |
| 5 | -89.977 | -5.2574E-01 | 1.2705E+01 | -1.662E+02 | 8.5965E+02 | -2.024E+03 | 2.2393E+03 | -9.4231E+02 |
| 6 | -1 | 1.9223E+00 | 2.5959E+00 | -7.7974E+01 | 4.1674E+02 | -1.0391E+03 | 1.2278E+03 | -5.4994E+02 |
| 7 | -5.4451 | -2.5244E+00 | 1.7396E+01 | -7.6435E+01 | 2.9758E+02 | -6.8425E+02 | 7.6459E+02 | -3.2256E+02 |
| 8 | -5.7367 | -1.0643E+00 | 9.7946E-01 | 1.0195E+00 | -2.774E+00 | 2.4741E+00 | -1.0618E+00 | 1.69E-01 |
| 9 | -4.0193 | -7.4004E-01 | 8.6395E-01 | -5.5405E-01 | -9.1522E-02 | 3.6266E-01 | -1.9242E-01 | 3.2555E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.51 | mm | 0.00604 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.49 | mm | 0.0199 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.98 | mm | 0.00784 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.44 | mm | 0.0115 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
