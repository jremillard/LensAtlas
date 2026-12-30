# Miniature camera lens, 7 elements, 4.03 mm, f/2

- lens: US11169360B2/embodiment-7
- source: US11169360B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
- f_number: 2
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly
comprising four lenses of +-+-, five lenses of +-+-, six lenses of +-+-+-, or seven lenses of
+-++++-, refractive powers". It has 7 elements and 12 aspheric surfaces. The focal length is 4.03 mm
at f/2, with a half field of 37.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.03 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6869 | 0.526 | 1.55 / 56.1 | element 1, asphere |
| 2 | 2.968 | 0.0297 | air |  |
| 3 | 3.2349 | 0.25 | 1.67 / 20.4 | element 2 |
| 4 | 1.649 | 0.1363 | air | asphere |
| 5 | 1.9157 | 0.5766 | 1.55 / 56.1 | element 3, asphere |
| 6 | 11.7452 | 0.1434 | air | asphere |
| 7 | 2.2366 | 0.2883 | 1.67 / 20.4 | element 4, asphere |
| 8 | 2.5973 | 0.2085 | air | asphere |
| 9 | 6.6434 | 0.2613 | 1.54 / 55.9 | element 5, asphere |
| 10 | 9.8334 | 0.3889 | air | asphere |
| 11 | -3.8241 | 0.3514 | 1.64 / 23.5 | element 6, asphere |
| 12 | -2.9042 | 0.557 | air | asphere |
| 13 | -4.7264 | 0.2539 | 1.54 / 55.9 | element 7, asphere |
| 14 | 6.1933 | 0.7343 | air | asphere |
| 15 | -18.012 | -0.03145 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.3965 | -6.3418E-03 | -5.6284E-03 | 4.1245E-04 | -4.9125E-03 | 1.6688E-03 | -9.7437E-05 |
| 4 | 0.2145 | -2.949E-03 | 1.4328E-02 | -3.3927E-02 | 1.5282E-02 | 5.2324E-03 | -6.2989E-03 |
| 5 | 0.4942 | 8.8598E-03 | 1.9574E-02 | 7.5414E-03 | 1.9384E-03 | 8.8337E-04 | 5.3131E-03 |
| 6 | 97.9878 | -1.0295E-01 | 8.3967E-02 | 6.3722E-02 | -2.4983E-01 | 2.7267E-01 | -9.7705E-02 |
| 7 | -13.3484 | 6.8622E-02 | -8.0925E-02 | 2.4971E-01 | -3.5454E-01 | 2.9038E-01 | -1.1816E-01 |
| 8 | -0.2711 | -1.0859E-02 | 1.708E-03 | 5.1104E-02 | 1.8242E-03 | -9.975E-03 | -8.5217E-03 |
| 9 | 0 | -1.7438E-02 | -1.3524E-02 | -2.3828E-02 | 8.9878E-04 | -9.1488E-03 | -5.309E-04 |
| 10 | 0 | 6.6576E-03 | -1.7142E-02 | 2.5956E-03 | -5.6638E-03 | -5.0675E-03 | 2.0086E-03 |
| 11 | 5.1328 | -1.774E-02 | -6.4845E-02 | -3.8382E-02 | 4.3057E-02 | -1.527E-02 | 7.5809E-03 |
| 12 | 1.0556 | 5.9711E-02 | -6.4016E-02 | 5.2878E-03 | 5.9276E-03 | 2.6254E-03 | -1.1689E-03 |
| 13 | -44.6756 | -3.2252E-02 | 8.7155E-03 | -1.9903E-04 | -9.3195E-05 | 2.1947E-06 | 4.0619E-07 |
| 14 | -10.851 | -4.8739E-02 | 1.1685E-02 | -1.3801E-03 | -3.246E-05 | 2.9013E-05 | -2.2785E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.0247 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 0.5 %
  short (4.010 instead of 4.03 mm).
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 4.01 mm and the patent prints 4.03. The indices are printed with two
  decimals only, which explains the difference; real rays focus sharply at the printed image plane.
  The tolerance of the expected value is wide enough for this.
