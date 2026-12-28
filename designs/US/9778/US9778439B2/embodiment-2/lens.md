# Miniature camera lens, 3 elements, 3.06 mm, f/2.2

- lens: US9778439B2/embodiment-2
- source: US9778439B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.06
- f_number: 2.2
- half_field_deg: 42.88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 3.06 mm at
f/2.2, with a half field of 42.88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.883 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02396 | air | stop |
| 2 | 2.23403 | 0.98457 | 1.544 / 56.09 | element 1, asphere |
| 3 | -2.6579 | 0.43781 | air | asphere |
| 4 | -0.57435 | 0.2967 | 1.642 / 22.46 | element 2, asphere |
| 5 | -0.85047 | 0.03148 | air | asphere |
| 6 | 2.2304 | 1.25686 | 1.544 / 56.09 | element 3, asphere |
| 7 | 3.1246 | 0.16422 | air | asphere |
| 8 | infinity | 0.27699 | 1.517 / 64.13 |  |
| 9 | infinity | 0.85611 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.9100856 | -9.025521E-02 | 2.015539E-01 | -1.311326E+00 | 2.820832E+00 | -3.539744E-01 | -1.143912E+01 | 2.249583E+01 |
| 3 | -49.63694 | -5.203468E-01 | 1.159073E+00 | -3.87725E+00 | 8.947129E+00 | -1.162091E+01 | 7.702905E+00 | -2.059587E+00 |
| 4 | -3.251183 | -9.385326E-01 | 2.558601E+00 | -1.794309E+00 | -1.603598E+00 | 5.021183E+00 | -6.153688E+00 | 4.351836E+00 |
| 5 | -2.830111 | -4.657463E-01 | 1.786277E+00 | -3.23244E+00 | 5.605032E+00 | -6.663977E+00 | 4.485671E+00 | -1.541404E+00 |
| 6 | -61.99993 | -5.234788E-02 | 1.969399E-01 | -7.485186E-01 | 1.393712E+00 | -1.557073E+00 | 1.06212E+00 | -4.212744E-01 |
| 7 | -4.519939 | -9.924235E-02 | 7.795285E-02 | -5.4888E-02 | 2.475031E-02 | -6.94541E-03 | 1.122065E-03 | -9.302509E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.656673E+01 | 3.428072E+00 |
| 3 | 5.642133E-03 | -1.939653E-03 |
| 4 | -1.573268E+00 | 1.943572E-01 |
| 5 | 2.361306E-01 | -2.052556E-02 |
| 6 | 8.441692E-02 | -5.712383E-03 |
| 7 | 3.673143E-06 | -1.768515E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.06 | mm | 0.0122 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.394 | mm | 0.0192 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.729 | mm | 0.0378 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.533 | mm | 0.0763 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.883 deg | 2.856 | mm | 0.0571 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
