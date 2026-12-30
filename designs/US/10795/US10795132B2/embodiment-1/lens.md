# Miniature camera lens, 6 elements, 3.748 mm, f/2

- lens: US10795132B2/embodiment-1
- source: US10795132B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.748
- f_number: 2
- half_field_deg: 43.135
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.748 mm at f/2, with a half field of
43.135 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.123 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.135 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.433 | 0.233 | 1.581 / 25.7 | element 1, asphere |
| 2 | 3.054 | 0.048 | air | asphere |
| 3 | 3.132 | 0.623 | 1.71 / 66.11 | element 2, asphere |
| 4 | 20.783 | 0.064 | air | asphere |
| 5 | 4.454 | 0.227 | 1.68 / 21 | element 3, asphere |
| 6 | 2.46 | 0.191 | air | asphere |
| 7 | 5.64 | 0.539 | 1.502 / 51.94 | element 4, asphere |
| 8 | -38.64 | 0.462 | air | asphere |
| 9 | -3.959 | 0.456 | 1.68 / 70 | element 5, asphere |
| 10 | -6.436 | 0.087 | air | asphere |
| 11 | 1.617 | 0.979 | 1.737 / 52.95 | element 6, asphere |
| 12 | 1.305 | 0.469 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.17 |  |
| 14 | infinity | 0.463 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.74378 | -2.8744251E-02 | -7.976134E-03 | -1.7581216E-02 | 2.4299338E-02 | -7.39365E-04 | -4.11051E-03 | -5.768169E-03 |
| 2 | 3.9076 | -1.6671456E-02 | -7.8627621E-02 | 4.5030835E-02 | 1.8253863E-02 | -2.3301655E-02 | -3.1200287E-02 | 8.658203E-03 |
| 3 | 6.9769 | 2.566621E-03 | -4.0599884E-02 | -4.553605E-02 | 2.2337696E-02 | -3.426476E-03 | 1.8687705E-02 | -5.6105008E-02 |
| 4 | -1603.3 | -6.4952264E-02 | 3.2600386E-02 | -1.3122779E-01 | 5.7455737E-02 | 9.164052E-03 | -1.3216769E-02 | 9.14682E-04 |
| 5 | -6.5161 | -1.5035834E-01 | 2.7241343E-02 | -2.6088369E-02 | -3.2328458E-02 | 8.4433467E-02 | -3.3306159E-02 | 9.86861E-04 |
| 6 | -10.146 | -1.066902E-02 | 4.1460475E-02 | -1.3299447E-01 | 2.0247601E-01 | -1.2319024E-01 | 3.3399735E-02 | -4.198102E-03 |
| 7 | -35.501 | 6.308779E-03 | -1.480532E-02 | 6.6328821E-02 | -5.580043E-02 | -2.300658E-03 | 2.4894676E-02 | -9.080976E-03 |
| 8 | 769.39 | -1.8824814E-02 | -7.9914251E-02 | 1.2599476E-01 | -9.6652075E-02 | 4.2863519E-02 | -6.500502E-03 | -2.83038E-04 |
| 9 | -62.992 | 1.4458085E-01 | -2.9584133E-01 | 3.940545E-01 | -4.3829196E-01 | 3.0502499E-01 | -1.1619251E-01 | 1.7890848E-02 |
| 10 | -4.4292 | -9.4407515E-02 | 2.1110512E-01 | -2.6283709E-01 | 1.7429639E-01 | -6.5249712E-02 | 1.27E-02 | -9.78E-04 |
| 11 | -12.175 | -9.4407515E-02 | 3.0894474E-02 | -3.18746E-03 | 4.87197E-05 | 4.19E-05 | 1.46E-06 | -9.85E-07 |
| 12 | -6.381 | -1.3773148E-01 | 1.5914592E-02 | -2.683665E-03 | 1.83528E-04 | 2.81E-06 | -6.44E-07 | -3.28E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.748 | mm | 0.015 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.094407515), so one of the two was probably copied by mistake. With the printed numbers rays
  off the axis do not meet in a sharp point. The other lenses of this applicant from the same time
  have the same fault. The number is as printed.
