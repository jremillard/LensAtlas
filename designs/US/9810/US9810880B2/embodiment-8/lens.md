# Miniature camera lens, 6 elements, 4.04 mm, f/2.25

- lens: US9810880B2/embodiment-8
- source: US9810880B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.04
- f_number: 2.25
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.04 mm at f/2.25, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.28 | air | stop |
| 2 | 1.578 | 0.489 | 1.542 / 62.9 | element 1, asphere |
| 3 | 6.88 | 0.112 | air | asphere |
| 4 | 13.909 | 0.25 | 1.661 / 20.4 | element 2, asphere |
| 5 | 4.484 | 0.35 | air | asphere |
| 6 | 20.087 | 0.358 | 1.544 / 55.9 | element 3, asphere |
| 7 | 15.334 | 0.15 | air | asphere |
| 8 | 4.011 | 0.24 | 1.614 / 25.6 | element 4, asphere |
| 9 | 3.037 | 0.281 | air | asphere |
| 10 | 11.483 | 0.63 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.732 | 0.567 | air | asphere |
| 12 | -3.945 | 0.419 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.932 | 0.5 | air | asphere |
| 14 | infinity | 0.1 | 1.517 / 64.2 |  |
| 15 | infinity | 0.324 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.78326 | -2.7778E-02 | 2.5223E-02 | -7.9169E-02 | 4.9813E-02 | 1.2865E-02 | -3.3418E-02 | 0 |
| 3 | 7.4092 | -5.3558E-02 | 1.5922E-02 | 8.8256E-02 | -1.7085E-01 | 1.2721E-01 | -3.8886E-02 | 0 |
| 4 | 56.895 | -1.033E-01 | 1.4779E-01 | -5.1003E-02 | -3.6139E-02 | 5.1443E-02 | -1.2E-02 | 0 |
| 5 | -7.6502 | -4.6276E-02 | 1.0589E-01 | 3.9333E-02 | -1.5926E-01 | 1.5274E-01 | -2.1958E-02 | 0 |
| 6 | 25.727 | -1.3181E-01 | 5.1845E-03 | -1.6873E-01 | 2.3176E-01 | -2.6435E-01 | 1.3853E-01 | 0 |
| 7 | -1 | -2.4199E-01 | 1.7466E-01 | -2.5648E-01 | 1.0743E-01 | 1.8951E-02 | -1.863E-02 | 0 |
| 8 | -50 | -3.5609E-01 | 2.2333E-01 | 2.9746E-02 | -1.9802E-01 | 1.3873E-01 | -1.6209E-02 | -1.1271E-02 |
| 9 | -6.5964 | -3.5353E-01 | 2.3226E-01 | -7.9415E-02 | 2.8174E-02 | -2.0003E-02 | 7.9617E-03 | -6.603E-04 |
| 10 | -1.0602 | -3.9897E-02 | -1.2193E-02 | -8.0425E-02 | 1.3956E-01 | -9.6827E-02 | 3.1311E-02 | -3.8706E-03 |
| 11 | -7.9685 | -1.1091E-01 | 1.5515E-01 | -1.7092E-01 | 1.0784E-01 | -3.4676E-02 | 5.3829E-03 | -3.2447E-04 |
| 12 | -28.354 | -3.199E-01 | 2.5656E-01 | -1.6671E-01 | 7.3115E-02 | -1.7951E-02 | 2.235E-03 | -1.1076E-04 |
| 13 | -15.419 | -1.1843E-01 | 6.3151E-02 | -2.584E-02 | 6.737E-03 | -1.0509E-03 | 8.7983E-05 | -3.0117E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.04 | mm | 0.0162 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.66 | mm | 0.0293 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.12 | mm | 0.081 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -122.32 | mm | 0.979 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -22.45 | mm | 0.18 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.81 | mm | 0.0225 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.32 | mm | 0.0186 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
