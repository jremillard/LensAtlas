# Miniature camera lens, 5 elements, 3.62 mm, f/2.1

- lens: US11092785B2/embodiment-4
- source: US11092785B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.62
- f_number: 2.1
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly
comprising five lenses of +−−+−, +−0+−, +−++−, +−+−−, or +−−−− refractive powers, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.62 mm
at f/2.1, with a half field of 41.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.307 | air | stop |
| 2 | 1.308 | 0.588 | 1.545 / 56.1 | element 1, asphere |
| 3 | 5.506 | 0.086 | air | asphere |
| 4 | 36.347 | 0.21 | 1.669 / 19.4 | element 2, asphere |
| 5 | 4.901 | 0.18 | air | asphere |
| 6 | infinity | 0.157 | air |  |
| 7 | -14.842 | 0.366 | 1.566 / 37.4 | element 3, asphere |
| 8 | -11.142 | 0.473 | air | asphere |
| 9 | 4.24 | 0.384 | 1.566 / 37.4 | element 4, asphere |
| 10 | 11.055 | 0.274 | air | asphere |
| 11 | 2.754 | 0.599 | 1.534 / 55.9 | element 5, asphere |
| 12 | 1.295 | 0.4 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.364 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.042309 | -2.7285E-02 | 2.1071E-01 | -9.6562E-01 | 2.3945E+00 | -3.5301E+00 | 2.7812E+00 | -9.7079E-01 |
| 3 | 16.854 | -1.4551E-01 | -1.3029E-01 | 1.0493E+00 | -2.8265E+00 | 3.9711E+00 | -3.1092E+00 | 1.0212E+00 |
| 4 | -99 | -1.4165E-01 | 1.6328E-01 | 1.2171E+00 | -4.2543E+00 | 6.9112E+00 | -5.9155E+00 | 2.1418E+00 |
| 5 | -12.888 | -6.5656E-03 | 2.6528E-01 | 4.5272E-01 | -1.1599E+00 | 5.3901E-01 | 1.1795E+00 | -9.2383E-01 |
| 7 | -30.875 | -2.5252E-01 | 1.0756E-01 | -5.9641E-01 | 2.6774E+00 | -6.9379E+00 | 9.1711E+00 | -5.1346E+00 |
| 8 | 32.766 | -2.1667E-01 | 5.4045E-03 | -7.1953E-02 | 4.3069E-01 | -8.2088E-01 | 7.2058E-01 | -2.2121E-01 |
| 9 | 0.86977 | 5.8512E-02 | -3.8471E-01 | 6.7087E-01 | -8.9777E-01 | 7.6396E-01 | -4.3223E-01 | 1.6023E-01 |
| 10 | -52.379 | 8.1312E-03 | -1.565E-01 | 2.6519E-01 | -3.0267E-01 | 1.9232E-01 | -6.7631E-02 | 1.312E-02 |
| 11 | -2.4179 | -4.3977E-01 | 1.8434E-01 | -1.1152E-03 | -2.146E-02 | 7.7565E-03 | -1.3702E-03 | 1.3515E-04 |
| 12 | -1.0629 | -4.1219E-01 | 2.9988E-01 | -1.7888E-01 | 7.6613E-02 | -2.1834E-02 | 3.9563E-03 | -4.3399E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 6.2447E-01 | 0 |
| 8 | 0 | 0 |
| 9 | -3.4135E-02 | 3.0804E-03 |
| 10 | -1.3026E-03 | 5.0754E-05 |
| 11 | -7.0872E-06 | 1.5263E-07 |
| 12 | 2.6196E-05 | -6.6735E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.49 | mm | 0.0679 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 76.24 | mm | 0.61 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.91 | mm | 0.0953 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.34 | mm | 0.0427 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
