# Miniature camera lens, 6 elements, 3.924 mm, f/2.0001

- lens: US10578835B2/embodiment-2
- source: US10578835B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.924
- f_number: 2.0001
- half_field_deg: 41.83
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.924 mm at f/2.0001, with a half field of
41.83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.235 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.91 | 0.227 | 1.5122 / 56.3 | element 1, asphere |
| 2 | 2.073 | 0.168 | air | asphere |
| 3 | 3.229 | 0.664 | 1.7616 / 56.8 | element 2, asphere |
| 4 | 12.751 | 0.289 | air | asphere |
| 5 | 3212.137 | 0.235 | 1.7286 / 23.49 | element 3, asphere |
| 6 | 3212.424 | 0.237 | air | asphere |
| 7 | -3 | 0.574 | 1.53 / 70 | element 4, asphere |
| 8 | -1.472 | 0.055 | air | asphere |
| 9 | -1.506 | 0.314 | 1.614 / 25.6 | element 5, asphere |
| 10 | -4.783 | 0.181 | air | asphere |
| 11 | 1.246 | 0.917 | 1.5216 / 43.52 | element 6, asphere |
| 12 | 1.377078 | 0.717 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.426 | -1.537242E-02 | 6.834532E-03 | -1.5700866E-02 | 1.2376787E-02 | -8.108838E-03 | 3.729723E-03 | -1.370913E-03 |
| 2 | 0.69536 | -2.2784753E-02 | -3.398145E-03 | 4.056935E-03 | -3.854763E-03 | -1.3573571E-02 | 6.555927E-03 | -1.07075E-03 |
| 3 | -12.93 | 3.1953922E-02 | -3.2638553E-02 | -2.281868E-03 | 4.2942233E-02 | -7.5492587E-02 | 3.7883917E-02 | -6.480622E-03 |
| 4 | 13.414 | -4.338937E-02 | -2.3665918E-02 | -3.5804021E-02 | 6.1065519E-02 | -6.4394711E-02 | 2.7462632E-02 | -2.242592E-03 |
| 5 | -1505700000000000000000000000000000000000 | -8.6547157E-02 | -4.3946953E-02 | -4.8371536E-02 | -4.34654E-03 | 2.5533801E-02 | 3.494846E-03 | -2.336029E-03 |
| 6 | -593470 | -5.2039734E-02 | 4.242308E-02 | -1.4154422E-01 | 1.5224063E-01 | -8.7976203E-02 | 2.1008873E-02 | 6.29415E-05 |
| 7 | 3.4741 | -3.7105426E-02 | 5.3460012E-02 | 6.319378E-02 | -5.3478035E-02 | -1.1889845E-02 | 1.9465791E-02 | -3.655598E-03 |
| 8 | -0.29799 | 2.88069E-04 | -3.776778E-02 | 6.2225079E-02 | -3.6309525E-02 | 1.8586007E-02 | -2.865301E-03 | -2.90003E-05 |
| 9 | -8.5722 | 2.388552E-03 | -1.9192685E-01 | 3.6363221E-01 | -4.2899068E-01 | 3.0056232E-01 | -1.1114021E-01 | 1.6559269E-02 |
| 10 | -16.632 | -1.543714E-01 | 2.388194E-01 | -2.5740519E-01 | 1.7162132E-01 | -6.3989801E-02 | 1.24E-02 | -9.71E-04 |
| 11 | -7.052 | -1.543714E-01 | 2.8578262E-02 | -2.204944E-03 | -2.0057E-04 | 1.32E-05 | 5.56E-06 | -5.34E-07 |
| 12 | -3.8018 | -1.0424866E-01 | 1.6185852E-02 | -2.782136E-03 | 2.91935E-04 | -1.78E-05 | 5.8E-07 | -1.18E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.924 | mm | 0.0157 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11 (-0.1543714),
  so one of the two was probably copied by mistake. With the printed numbers rays off the axis do
  not meet in a sharp point. The other lenses of this applicant from the same time have the same
  fault. The number is as printed.
