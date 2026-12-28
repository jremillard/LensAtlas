# Miniature camera lens, 6 elements, 3.803 mm, f/2

- lens: US11314054B2/embodiment-2
- source: US11314054B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.803
- f_number: 2
- half_field_deg: 40.38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.803 mm at f/2, with a half field of
40.38 degrees.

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
- Half field: 40.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.045 | air | stop in the patent, stop |
| 2 | 2.214 | 0.485 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | -13.637 | 0.087 | air | 2 in the patent, asphere |
| 4 | -15.459 | 0.402 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -12.504 | 0.062 | air | 4 in the patent, asphere |
| 6 | 3.432 | 0.22 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.035 | 0.378 | air | 6 in the patent, asphere |
| 8 | 25.527 | 0.297 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 8.032 | 0.285 | air | 8 in the patent, asphere |
| 10 | -9.083 | 0.684 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.176 | 0.512 | air | 10 in the patent, asphere |
| 12 | -8.216 | 0.393 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.522 | 0.734 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.11651 | -4.0884E-02 | -1.0906E-01 | 7.8533E-02 | 1.1281E-01 | -5.9359E-01 | 6.8968E-01 | -2.5963E-01 |
| 3 | 0 | -7.8437E-02 | 8.008E-03 | -2.8516E-02 | 3.1551E-02 | -1.6867E-02 | 0 | 0 |
| 4 | 0 | 6.0865E-02 | 4.8463E-02 | 5.4834E-03 | 1.3049E-02 | 3.7536E-04 | -2.6851E-02 | 1.3239E-02 |
| 5 | 0 | 5.1788E-02 | -4.6861E-02 | 2.3889E-02 | 3.4178E-04 | 2.4857E-03 | 0 | 0 |
| 6 | 0 | -1.5427E-01 | 2.8764E-03 | 7.4421E-03 | 6.6442E-03 | 7.1251E-03 | 2.2255E-02 | -1.6291E-02 |
| 7 | -8.8566 | -1.1375E-02 | -1.9394E-02 | 4.4156E-02 | -7.9812E-03 | -4.3736E-03 | 6.6502E-03 | 4.3227E-04 |
| 8 | 0 | -1.5577E-01 | 7.5159E-02 | 3.1224E-03 | -2.2246E-02 | -6.891E-03 | 1.757E-02 | -8.0198E-03 |
| 9 | 0 | -1.7059E-01 | 4.7367E-02 | 6.7051E-04 | -4.3871E-03 | -2.5869E-03 | 1.5223E-03 | 2.5194E-04 |
| 10 | -73.215 | -5.7791E-02 | -3.736E-02 | 1.8748E-02 | 3.2024E-04 | -3.7995E-03 | -1.3587E-04 | 6.4732E-04 |
| 11 | -3.4031 | -6.2626E-02 | 1.8878E-02 | -2.8015E-03 | -1.3422E-03 | 5.8498E-04 | 3.7647E-04 | -1.3369E-04 |
| 12 | 0 | -3.3529E-02 | 8.2469E-03 | -6.6371E-04 | 3.045E-05 | -1.2325E-06 | -9.0734E-08 | 1.2503E-08 |
| 13 | -7.9862 | -3.2428E-02 | 5.8866E-03 | -7.9325E-04 | 3.6516E-05 | -6.4174E-08 | -6.705E-08 | 1.0414E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.803 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.38 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
