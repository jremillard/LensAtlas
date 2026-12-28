# Miniature camera lens, 6 elements, 3.626 mm, f/2.1

- lens: US10816770B2/embodiment-1
- source: US10816770B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.626
- f_number: 2.1
- half_field_deg: 38.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.626 mm at f/2.1, with a half field of
38.99 degrees.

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
- Half field: 38.99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.786 | 0.215 | 1.8929 / 20.36 | 1 in the patent, element 1, asphere |
| 3 | 1.388 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.325 | 0.528 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 6.744 | 0.176 | air | 4 in the patent, asphere |
| 6 | 2.869 | 0.22 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 2.812 | 0.344 | air | 6 in the patent, asphere |
| 8 | -4.894 | 0.381 | 1.713 / 53.87 | 7 in the patent, element 4, asphere |
| 9 | -2.379 | 0.394 | air | 8 in the patent, asphere |
| 10 | -0.919 | 0.309 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.183 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.813 | 0.916 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.301 | 0.839 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.48768 | -1.1112E-01 | 3.2978E-02 | -4.204E-02 | -2.7305E-02 | 4.3795E-03 | 9.8945E-02 | -7.4383E-02 |
| 3 | -3.1987 | -1.6181E-01 | 1.7134E-01 | -5.7046E-02 | -2.6804E-01 | 1.2056E-01 | 4.0883E-01 | -3.3424E-01 |
| 4 | 0.52705 | -2.7944E-01 | 3.1363E-01 | -2.0416E-01 | -1.5568E-01 | 1.339E-01 | 1.7581E-01 | -1.8528E-01 |
| 5 | -60 | -8.2448E-02 | 5.7923E-02 | -4.0175E-02 | -2.7434E-02 | 4.3782E-02 | -3.2322E-02 | 4.2499E-02 |
| 6 | -5.0837 | -2.0016E-01 | -5.1797E-02 | -3.7182E-02 | 1.0471E-01 | 3.9246E-02 | -1.0706E-01 | 1.1128E-01 |
| 7 | -3.1124 | -1.054E-01 | -7.0595E-02 | 6.8329E-02 | 1.0029E-01 | -6.5986E-02 | -1.0151E-01 | 1.2541E-01 |
| 8 | 0 | -1.0006E-01 | 1.2959E-02 | 2.1488E-02 | -5.9854E-03 | 2.8842E-03 | 6.3955E-03 | -2.4219E-02 |
| 9 | 2.3771 | -8.5825E-02 | 4.2969E-02 | 1.4555E-02 | 2.0466E-03 | 4.0329E-03 | 1.3989E-03 | -1.7201E-03 |
| 10 | -4.2912 | -7.4365E-02 | 7.8285E-03 | 1.1854E-03 | -2.4745E-03 | -2.3687E-03 | -5.4278E-04 | 1.5327E-03 |
| 11 | -3.3208 | 1.0604E-02 | -2.4541E-02 | 1.3603E-03 | 1.2926E-03 | 3.5185E-04 | 9.7811E-05 | -7.2986E-05 |
| 12 | -12.507 | -1.0447E-01 | 1.665E-02 | 1.9788E-04 | -4.4746E-05 | 1.0205E-05 | -3.5344E-06 | -3.4049E-07 |
| 13 | -5.7276 | -4.3785E-02 | 8.6642E-03 | -1.2407E-03 | 6.6101E-05 | -2.1275E-06 | 1.852E-07 | 1.67E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.626 | mm | 0.0145 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.99 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
