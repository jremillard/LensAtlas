# Miniature camera lens, 6 elements, 3.347 mm, f/2.2

- lens: US11221465B2/embodiment-1
- source: US11221465B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.347
- f_number: 2.2
- half_field_deg: 43.94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.347 mm at f/2.2, with a half field of
43.94 degrees.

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
- Half field: 43.94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.075 | air | stop in the patent, stop |
| 2 | 2.908 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 3.666 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.785 | 0.398 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 6.251 | 0.219 | air | 4 in the patent, asphere |
| 6 | -4.699 | 0.22 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | -4.656 | 0.395 | air | 6 in the patent, asphere |
| 8 | -2.255 | 0.477 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.814 | 0.196 | air | 8 in the patent, asphere |
| 10 | -1.996 | 0.22 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -3.342 | 0.044 | air | 10 in the patent, asphere |
| 12 | 1.288 | 0.847 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.184 | 0.926 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 3.2673 | -1.4393E-02 | 1.628E-01 | 2.112E-01 | -1.0662E+00 | -1.2854E+00 | 6.6206E+00 | -5.4063E+00 |
| 3 | 20.02 | 1.89E-01 | 2.5348E-01 | -1.164E+00 | -2.3346E-01 | 1.6232E+00 | 5.7825E+00 | -1.2949E+01 |
| 4 | 3.2755 | 1.4039E-01 | -1.7352E-01 | -5.1151E-01 | -6.7598E-01 | 1.5548E+00 | 3.8143E+00 | -1.2192E+01 |
| 5 | -53.739 | -1.0485E-01 | -2.7942E-01 | -1.1645E-01 | 5.1097E-01 | -1.7252E-01 | -4.4764E+00 | 6.2713E+00 |
| 6 | 14.099 | -1.688E-01 | -1.9402E-01 | 3.7152E-02 | 6.7997E-01 | 7.1341E-01 | 1.5044E+00 | -2.394E+00 |
| 7 | 13.366 | -4.3988E-02 | -7.1679E-02 | 2.0414E-01 | 3.4614E-01 | 1.0974E-02 | 7.2158E-01 | -7.996E-01 |
| 8 | -16.008 | -1.4282E-01 | 7.5146E-02 | -2.6983E-02 | -5.0071E-02 | 2.9697E-02 | 1.5811E-01 | -1.5824E-01 |
| 9 | 1.3177 | -8.891E-02 | 7.2577E-02 | 2.1161E-02 | -1.6459E-03 | 3.5277E-04 | 1.9603E-03 | 1.7294E-03 |
| 10 | -38.951 | -1.0877E-01 | -2.333E-03 | 7.2183E-03 | -3.2025E-03 | -6.0534E-03 | 7.429E-04 | 9.0318E-04 |
| 11 | -6.3959 | 1.745E-02 | -2.8026E-02 | -1.6907E-03 | 7.7798E-04 | 4.8262E-04 | 1.8005E-04 | -4.3471E-05 |
| 12 | -13.083 | -7.2978E-02 | 1.1195E-02 | 1.4318E-04 | -4.6752E-05 | -5.176E-06 | -2.0366E-06 | 3.2388E-07 |
| 13 | -4.5854 | -4.7816E-02 | 8.2606E-03 | -1.0207E-03 | 4.9517E-05 | -3.773E-07 | -5.7977E-08 | 4.8827E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.347 | mm | 0.0134 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.94 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
