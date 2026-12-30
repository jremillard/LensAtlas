# Miniature camera lens, 5 elements, 2.773 mm, f/2.4

- lens: US9927595B2/embodiment-3
- source: US9927595B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.773
- f_number: 2.4
- half_field_deg: 38.95
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.773 mm at f/2.4, with a half field of
38.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5482 | 0.365 | 1.544 / 56.1 | element 1, asphere |
| 2 | -4.76373 | 0.02 | air | asphere |
| 3 | infinity | 0.03 | air | stop |
| 4 | 3.13608 | 0.2 | 1.636 / 23.9 | element 2, asphere |
| 5 | 1.13344 | 0.265 | air | asphere |
| 6 | 4.79957 | 0.322 | 1.544 / 56.1 | element 3, asphere |
| 7 | -11.41386 | 0.455 | air | asphere |
| 8 | -2.9538 | 0.44 | 1.544 / 56.1 | element 4, asphere |
| 9 | -0.80249 | 0.263 | air | asphere |
| 10 | -7.67356 | 0.302 | 1.544 / 56.1 | element 5, asphere |
| 11 | 0.92807 | 0.402 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.247 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.472266 | -1.83261E-02 | -8.73144E-02 | 2.07263E-01 | -7.32316E-02 | -1.04099E+00 | 6.56942E-01 | 4.06723E-01 |
| 2 | -5.44952 | 1.0794E-01 | 5.409E-02 | -5.83754E-01 | 3.3564E-01 | 0 | 0 | 0 |
| 4 | -76.9794 | 2.378E-02 | 6.19147E-01 | -2.12998E+00 | 2.11097E+00 | -2.67839E-01 | 0 | 0 |
| 5 | -6.48306 | 4.89782E-02 | 5.36426E-01 | -1.25994E+00 | 5.19101E-01 | 1.52614E+00 | -2.08532E+00 | 7.23775E-01 |
| 6 | -21.813 | -1.36236E-01 | 1.40198E-01 | -5.74019E-02 | 2.32518E-01 | 5.21208E-01 | -5.0984E-01 | -8.11985E-02 |
| 7 | -2.1197 | -1.3056E-01 | 1.27812E-02 | -1.65892E-01 | 1.98974E-01 | 3.93661E-01 | -4.7343E-01 | 5.57866E-01 |
| 8 | 0 | -5.06452E-03 | -1.93551E-02 | 6.06798E-02 | -1.44361E-01 | -1.45152E-03 | 6.94533E-02 | -1.15955E-02 |
| 9 | -4.10594 | -1.75383E-01 | 2.96061E-01 | -1.52665E-01 | 4.92625E-03 | 2.16895E-02 | -2.06232E-03 | -3.23406E-03 |
| 10 | 0 | -1.17324E-01 | 3.90764E-02 | 2.29827E-03 | -1.46364E-03 | -4.6929E-05 | 5.02088E-05 | -1.97339E-05 |
| 11 | -7.69069 | -1.14763E-01 | 4.94443E-02 | -1.78088E-02 | 2.64939E-03 | -1.3555E-04 | 8.69419E-07 | 2.83335E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.773 | mm | 0.0111 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
