# Miniature camera lens, 6 elements, 3.814 mm, f/2

- lens: US10914917B2/embodiment-1
- source: US10914917B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.814
- f_number: 2
- half_field_deg: 42.635
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.814 mm at f/2, with a half field of
42.635 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.114 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.635 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.546 | 0.22 | 1.52 / 22.508 | element 1, asphere |
| 2 | 3.028 | 0.048 | air | asphere |
| 3 | 3.087 | 0.616 | 1.634 / 70.01 | element 2, asphere |
| 4 | 23.817 | 0.044 | air | asphere |
| 5 | 4.075 | 0.425 | 1.709 / 23.5 | element 3, asphere |
| 6 | 2.542 | 0.186 | air | asphere |
| 7 | 5.662 | 0.504 | 1.545 / 70.01 | element 4, asphere |
| 8 | -38.476 | 0.463 | air | asphere |
| 9 | -3.926 | 0.456 | 1.656 / 48.917 | element 5, asphere |
| 10 | -6.494 | 0.092 | air | asphere |
| 11 | 1.62 | 0.972 | 1.733 / 43.711 | element 6, asphere |
| 12 | 1.292 | 0.475 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.167 |  |
| 14 | infinity | 0.468 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.573 | -2.6603791E-02 | -1.5177845E-02 | -1.9262383E-02 | 2.4872197E-02 | 4.90472E-04 | -5.331797E-03 | -8.00219E-03 |
| 2 | 2.8828 | -2.9135916E-02 | -6.8166279E-02 | 4.2780064E-02 | 1.4340174E-02 | -2.6312789E-02 | -3.3455228E-02 | 6.203259E-03 |
| 3 | 6.9571 | 8.456535E-03 | -4.8557829E-02 | -4.6464882E-02 | 1.7250647E-02 | -8.88495E-03 | 1.310145E-02 | -5.6122468E-02 |
| 4 | -2410.5 | -7.1905404E-02 | 2.0441794E-02 | -1.2985935E-01 | 6.069989E-02 | 9.32546E-03 | -1.3405948E-02 | 5.68216E-04 |
| 5 | -6.9338 | -1.4901702E-01 | 3.0529267E-02 | -2.5745915E-02 | -3.2389798E-02 | 8.4129212E-02 | -3.3152474E-02 | 9.98421E-04 |
| 6 | -8.1156 | -1.2076854E-02 | 3.7268184E-02 | -1.366668E-01 | 2.0128013E-01 | -1.2331558E-01 | 3.3870086E-02 | -3.943206E-03 |
| 7 | -35.559 | 6.514497E-03 | -1.5746779E-02 | 6.6265912E-02 | -5.623015E-02 | -2.858678E-03 | 2.5078058E-02 | -8.951769E-03 |
| 8 | 757.04 | -1.89187E-02 | -7.9854976E-02 | 1.2593286E-01 | -9.6887303E-02 | 4.2753024E-02 | -6.492507E-03 | -2.69883E-04 |
| 9 | -75.663 | 1.421004E-01 | -2.9626737E-01 | 3.9313706E-01 | -4.3820909E-01 | 3.050212E-01 | -1.1623261E-01 | 1.7830976E-02 |
| 10 | -5.4972 | -9.4116188E-02 | 2.1125387E-01 | -2.6273688E-01 | 1.7430355E-01 | -6.5254459E-02 | 1.27E-02 | -9.79E-04 |
| 11 | -12.313 | -9.4116188E-02 | 3.0865165E-02 | -3.193125E-03 | 4.89168E-05 | 4.18E-05 | 1.51E-06 | -9.93E-07 |
| 12 | -6.1649 | -1.3774493E-01 | 1.5931119E-02 | -2.682215E-03 | 1.83541E-04 | 2.79E-06 | -6.43E-07 | -2.57E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.814 | mm | 0.0153 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.094116188), so one of the two was probably copied by mistake. With the printed numbers rays
  off the axis do not meet in a sharp point. The other lenses of this applicant from the same time
  have the same fault. The number is as printed.
