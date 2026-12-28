# Miniature camera lens, 8 elements, 8.55 mm, f/2.2

- lens: US11754811B2/embodiment-3
- source: US11754811B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.55
- f_number: 2.2
- half_field_deg: 24.63
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 8 elements and 16 aspheric surfaces. The focal length is 8.55 mm at f/2.2, with a half
field of 24.63 degrees.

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
- Half field: 24.63 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6 | air | stop in the patent, stop |
| 2 | 2.84 | 0.908 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 33.781 | 0.07 | air | 2 in the patent, asphere |
| 4 | 26.091 | 0.273 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 276.995 | 0.047 | air | 4 in the patent, asphere |
| 6 | 6.44 | 0.2 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 2.969 | 1.442 | air | 6 in the patent, asphere |
| 8 | 9.462 | 0.25 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 9.284 | 0.608 | air | 8 in the patent, asphere |
| 10 | 6.09 | 0.701 | 1.5346 / 55.7 | 9 in the patent, element 5, asphere |
| 11 | 14.343 | 0.878 | air | 10 in the patent, asphere |
| 12 | -17.736 | 0.739 | 1.5844 / 28.22 | 11 in the patent, element 6, asphere |
| 13 | -8.464 | 0.501 | air | 12 in the patent, asphere |
| 14 | 13.013 | 0.536 | 1.5346 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | 2.777 | 0.382 | air | 14 in the patent, asphere |
| 16 | -8.121 | 0.35 | 1.5346 / 55.7 | 15 in the patent, element 8, asphere |
| 17 | -8.999 | 0.62 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.238 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.19534 | 1.0132E-03 | 3.8422E-05 | 1.8189E-05 | -3.2809E-06 | -1.0844E-07 | 3.9489E-08 | -2.4443E-09 |
| 3 | 30.355 | 1.4688E-03 | 2.602E-04 | -2.4788E-04 | 7.89E-05 | -1.4476E-05 | 1.5413E-06 | -9.3362E-08 |
| 4 | 90 | 5.0633E-03 | -3.9569E-03 | 1.0286E-03 | -6.075E-04 | 2.5349E-04 | -5.0193E-05 | 3.7847E-06 |
| 5 | -90 | 3.0703E-03 | -4.0189E-03 | 3.361E-05 | 7.165E-04 | -3.0958E-04 | 6.3534E-05 | -7.2574E-06 |
| 6 | -46.655 | -1.3358E-02 | 1.3007E-02 | -6.735E-03 | 3.4132E-03 | -1.1045E-03 | 1.8669E-04 | -1.2676E-05 |
| 7 | -3.1396 | -1.7981E-02 | 2.6767E-02 | -1.5318E-02 | 9.5149E-03 | -5.2912E-03 | 2.3918E-03 | -7.6424E-04 |
| 8 | 12.816 | -1.1692E-02 | 2.1082E-03 | -9.5063E-05 | -7.6131E-05 | 8.2987E-05 | -1.3755E-05 | -1.7105E-08 |
| 9 | 4.6593 | -1.7006E-02 | 3.2353E-03 | 2.0415E-04 | -7.0241E-04 | 5.6002E-04 | -2.2503E-04 | 5.6779E-05 |
| 10 | -5.6426 | -1.4177E-02 | 6.4305E-04 | 5.3795E-04 | -3.2476E-04 | 8.4407E-05 | -9.3552E-06 | 3.3376E-07 |
| 11 | -67.386 | -1.4832E-02 | -2.3721E-03 | 1.6526E-03 | -7.1212E-04 | 1.7511E-04 | -2.8406E-05 | 2.8413E-06 |
| 12 | 55.642 | -7.6056E-03 | -1.0217E-02 | 3.92E-03 | -1.3626E-03 | 3.7314E-04 | -7.5468E-05 | 8.1021E-06 |
| 13 | 2.8158 | -1.698E-03 | -9.6131E-03 | 3.7437E-03 | -9.2822E-04 | 1.7014E-04 | -2.7237E-05 | 3.5845E-06 |
| 14 | -90 | -8.6758E-02 | 2.0619E-02 | -8.7738E-03 | 4.8082E-03 | -1.7156E-03 | 3.5949E-04 | -4.3452E-05 |
| 15 | -12.052 | -5.238E-02 | 1.1929E-02 | -2.7136E-03 | 6.0502E-04 | -1.656E-04 | 3.2022E-05 | -3.3762E-06 |
| 16 | 5.5099 | -4.9225E-02 | 5.0474E-02 | -2.3684E-02 | 6.6356E-03 | -1.276E-03 | 1.6616E-04 | -1.3556E-05 |
| 17 | 5.3747 | -3.7187E-02 | 3.6281E-02 | -1.3867E-02 | 2.9898E-03 | -4.0667E-04 | 3.5762E-05 | -1.9752E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 6.257E-11 | -5.914E-13 |
| 3 | 2.9805E-09 | -3.887E-11 |
| 4 | 0 | 0 |
| 5 | 4.0791E-07 | 0 |
| 6 | 0 | 0 |
| 7 | 1.4584E-04 | -1.2166E-05 |
| 8 | 0 | 0 |
| 9 | -8.2517E-06 | 4.9276E-07 |
| 10 | 0 | 0 |
| 11 | -1.358E-07 | 0 |
| 12 | -2.6657E-07 | 0 |
| 13 | -3.0296E-07 | 1.1601E-08 |
| 14 | 2.784E-06 | -7.2988E-08 |
| 15 | 1.783E-07 | -3.7159E-09 |
| 16 | 6.1447E-07 | -1.171E-08 |
| 17 | 6.2261E-08 | -8.5148E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.55 | mm | 0.0342 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.63 deg | 4 | mm | 0.08 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
