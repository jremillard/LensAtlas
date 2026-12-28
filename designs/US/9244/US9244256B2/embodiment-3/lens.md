# Miniature camera lens, 5 elements, 4.41 mm, f/2.25

- lens: US9244256B2/embodiment-3
- source: US9244256B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.41
- f_number: 2.25
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.41 mm at f/2.25, with a half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.291 | air | stop |
| 2 | 1.662 | 0.586 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.837 | 0.05 | air | asphere |
| 4 | 3.549 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.243 | 0.584 | air | asphere |
| 6 | -5.768 | 0.544 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.471 | 0.236 | air | asphere |
| 8 | -0.746 | 0.32 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.139 | 0.055 | air | asphere |
| 10 | 1.514 | 0.832 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.977 | 0.8 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.954 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.48722 | 4.3721E-03 | 3.7471E-02 | -1.0476E-01 | 1.2945E-01 | -7.4717E-02 | 0 | 0 |
| 3 | -90 | -1.6923E-01 | 3.55E-01 | -4.2835E-01 | 2.0686E-01 | -4.194E-02 | 0 | 0 |
| 4 | -56.347 | -6.5447E-02 | 1.8948E-01 | -7.3237E-02 | -2.3819E-01 | 2.6846E-01 | -7.0669E-02 | 0 |
| 5 | -2.8545 | -1.8805E-02 | 1.6157E-01 | -1.4553E-01 | 8.6349E-02 | -4.9139E-02 | 3.8814E-02 | 0 |
| 6 | -19.215 | -1.0806E-01 | -2.5937E-02 | 9.9991E-02 | -2.1302E-01 | 1.0286E-01 | 0 | 0 |
| 7 | -20.13 | -2.6242E-01 | 8.8475E-02 | 7.801E-02 | -1.0926E-01 | 4.1174E-02 | -1.8465E-03 | 0 |
| 8 | -4.9678 | -5.1339E-01 | 8.6528E-01 | -1.2807E+00 | 1.5717E+00 | -1.1453E+00 | 4.3591E-01 | -6.8449E-02 |
| 9 | -5.377 | -3.7181E-01 | 4.971E-01 | -5.2372E-01 | 4.1116E-01 | -1.7921E-01 | 3.7988E-02 | -3.0491E-03 |
| 10 | -15.214 | -1.1198E-01 | -3.5718E-03 | 1.7138E-02 | -3.7048E-03 | 1.2846E-05 | 6.9852E-05 | -5.6719E-06 |
| 11 | -3.0271 | -1.3597E-01 | 5.5435E-02 | -1.9596E-02 | 5.0413E-03 | -8.4298E-04 | 7.9329E-05 | -3.1166E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.41 | mm | 0.0176 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.75 | mm | 0.03 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.29 | mm | 0.0823 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.51 | mm | 0.0601 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.94 | mm | 0.0395 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.28 | mm | 0.0582 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
