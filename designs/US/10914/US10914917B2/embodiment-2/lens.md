# Miniature camera lens, 6 elements, 3.876 mm, f/2

- lens: US10914917B2/embodiment-2
- source: US10914917B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.876
- f_number: 2
- half_field_deg: 42.18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.876 mm at f/2, with a half field of
42.18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.117 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.541 | 0.22 | 1.551 / 24.214 | element 1, asphere |
| 2 | 3.044 | 0.046 | air | asphere |
| 3 | 3.085 | 0.614 | 1.642 / 50.409 | element 2, asphere |
| 4 | 23.96 | 0.04 | air | asphere |
| 5 | 3.973 | 0.429 | 2.007 / 23.5 | element 3, asphere |
| 6 | 2.521 | 0.182 | air | asphere |
| 7 | 5.663 | 0.515 | 1.548 / 63.732 | element 4, asphere |
| 8 | -38.373 | 0.465 | air | asphere |
| 9 | -3.893 | 0.458 | 1.666 / 46.069 | element 5, asphere |
| 10 | -6.28 | 0.095 | air | asphere |
| 11 | 1.598 | 0.982 | 1.82 / 47.601 | element 6, asphere |
| 12 | 1.285 | 0.499 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.167 |  |
| 14 | infinity | 0.492 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.40209 | -2.6095105E-02 | -1.4604988E-02 | -1.9652951E-02 | 2.4125043E-02 | -3.83019E-04 | -6.26279E-03 | -8.920155E-03 |
| 2 | 2.6772 | -3.1511682E-02 | -7.0613841E-02 | 4.3459936E-02 | 1.4335086E-02 | -2.6107281E-02 | -3.3151958E-02 | 6.523946E-03 |
| 3 | 6.9384 | 1.1292685E-02 | -4.6691476E-02 | -4.5665179E-02 | 1.7497556E-02 | -8.884113E-03 | 1.2990952E-02 | -5.6413881E-02 |
| 4 | -6645.1 | -7.5450056E-02 | 1.9801503E-02 | -1.3000333E-01 | 6.1021612E-02 | 9.586119E-03 | -1.3226554E-02 | 6.89725E-04 |
| 5 | -3.8876 | -1.441568E-01 | 3.1366281E-02 | -2.5790596E-02 | -3.2529306E-02 | 8.4063941E-02 | -3.3187541E-02 | 9.60674E-04 |
| 6 | -8.6699 | -1.4356232E-02 | 3.5454287E-02 | -1.367774E-01 | 2.0144936E-01 | -1.232042E-01 | 3.3924443E-02 | -3.916288E-03 |
| 7 | -31.392 | 7.320019E-03 | -1.5463916E-02 | 6.6587771E-02 | -5.6179961E-02 | -2.833615E-03 | 2.5023602E-02 | -8.977866E-03 |
| 8 | 758.22 | -2.006248E-02 | -8.0412969E-02 | 1.2585518E-01 | -9.685243E-02 | 4.2827189E-02 | -6.497238E-03 | -2.69844E-04 |
| 9 | -91.138 | 1.4776729E-01 | -2.9568231E-01 | 3.9394075E-01 | -4.3821696E-01 | 3.0549659E-01 | -1.1632111E-01 | 1.7857252E-02 |
| 10 | -6.0488 | -9.4010687E-02 | 2.1138065E-01 | -2.6258929E-01 | 1.743238E-01 | -6.5257691E-02 | 1.27E-02 | -9.79E-04 |
| 11 | -12.054 | -9.4010687E-02 | 3.088714E-02 | -3.191194E-03 | 4.84797E-05 | 4.17E-05 | 1.49E-06 | -9.99E-07 |
| 12 | -7.1714 | -1.3760074E-01 | 1.5951586E-02 | -2.679774E-03 | 1.83811E-04 | 2.81E-06 | -6.42E-07 | -2.49E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.876 | mm | 0.0155 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.094010687), so one of the two was probably copied by mistake. With the printed numbers rays
  off the axis do not meet in a sharp point. The other lenses of this applicant from the same time
  have the same fault. The number is as printed.
