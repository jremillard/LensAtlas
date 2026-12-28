# Miniature camera lens, 5 elements, 4.215 mm, f/1.4

- lens: US9798111B2/embodiment-3
- source: US9798111B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.215
- f_number: 1.4
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.215 mm at
f/1.4, with a half field of 41 degrees.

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
- Half field: 41.001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.687 | air | stop |
| 2 | 2.107858171 | 0.641 | 1.565 / 58 | element 1, asphere |
| 3 | 4.367280319 | 0.588 | air | asphere |
| 4 | 2.473705396 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.211841597 | 0.24 | air | asphere |
| 6 | 12.72336466 | 0.459 | 1.607 / 26.6 | element 3, asphere |
| 7 | -115.5951023 | 0.328 | air | asphere |
| 8 | -6.85096174 | 1.056 | 1.565 / 58 | element 4, asphere |
| 9 | -1.004506893 | 0.05 | air | asphere |
| 10 | 8.497823382 | 0.487 | 1.607 / 26.6 | element 5, asphere |
| 11 | 0.992971286 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.13 |  |
| 13 | infinity | 0.911 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.5830556 | -1.070256E-02 | 4.253747E-03 | -3.713903E-03 | 1.165929E-03 | -1.931507E-04 | -1.220784E-06 |
| 3 | 3.71291 | -7.838198E-03 | -2.806486E-03 | 4.001564E-03 | -1.724823E-03 | 1.157773E-04 | 7.657999E-05 |
| 4 | -6.501147 | -3.172762E-02 | -2.314911E-02 | -3.023E-03 | -2.085009E-04 | -7.055315E-04 | 6.982472E-04 |
| 5 | -1.394533 | -5.387515E-02 | -6.561042E-03 | -1.428945E-03 | 2.18371E-03 | -1.139975E-04 | 8.224819E-05 |
| 6 | -9.280279 | -3.164638E-02 | 3.181452E-03 | 7.749236E-05 | 1.015903E-03 | 3.414263E-04 | -1.010114E-04 |
| 7 | -50 | -2.452898E-02 | -1.729713E-02 | 2.644143E-03 | -1.295418E-05 | -1.597281E-04 | 2.641922E-04 |
| 8 | -48.01895 | 1.085675E-02 | -1.18942E-02 | -3.513299E-03 | 1.106739E-03 | 4.833231E-04 | -1.015426E-04 |
| 9 | -5.058414 | -2.637122E-02 | 2.898145E-03 | 2.940576E-04 | -3.652221E-05 | -4.75068E-05 | 1.244993E-05 |
| 10 | -45.49012 | -5.595745E-02 | -3.022457E-03 | 2.536217E-03 | -3.611607E-04 | 3.80171E-05 | -2.133418E-05 |
| 11 | -7.579484 | -3.757511E-02 | 5.329524E-03 | -5.263819E-04 | -1.204141E-05 | 5.148148E-06 | -4.264678E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.215 | mm | 0.0169 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.52 | mm | 0.0522 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -45.696 | mm | 0.366 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 18.781 | mm | 0.15 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.949 | mm | 0.0156 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.886 | mm | 0.0151 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
