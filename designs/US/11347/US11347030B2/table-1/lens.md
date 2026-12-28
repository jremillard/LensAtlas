# Miniature camera lens, 7 elements, 4.966 mm, f/1.7

- lens: US11347030B2/table-1
- source: US11347030B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.966
- f_number: 1.7
- half_field_deg: 38.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Apple Inc. from the patent "Imaging lens system". It has 7 elements and
14 aspheric surfaces. The focal length is 4.966 mm at f/1.7, with a half field of 38.35 degrees.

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
- Half field: 38.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | infinity | -0.445 | air | 1 in the patent |
| 3 | 2.304 | 0.783 | 1.545 / 56 | 2 in the patent, element 1, asphere |
| 4 | 88.9 | 0.04 | air | 3 in the patent, asphere |
| 5 | 3.841 | 0.23 | 1.608 / 26.9 | 4 in the patent, element 2, asphere |
| 6 | 2.195 | 0.466 | air | 5 in the patent, asphere |
| 7 | 18.743 | 0.231 | 1.671 / 19.5 | 6 in the patent, element 3, asphere |
| 8 | 8.569 | 0.238 | air | 7 in the patent, asphere |
| 9 | 16.112 | 0.606 | 1.545 / 56 | 8 in the patent, element 4, asphere |
| 10 | -4.953 | 0.404 | air | 9 in the patent, asphere |
| 11 | -1.217 | 0.37 | 1.608 / 26.9 | 10 in the patent, element 5, asphere |
| 12 | -1.845 | 0.04 | air | 11 in the patent, asphere |
| 13 | 1.562 | 0.498 | 1.545 / 56 | 12 in the patent, element 6, asphere |
| 14 | 3.3 | 1.049 | air | 13 in the patent, asphere |
| 15 | -4.722 | 0.38 | 1.509 / 56.5 | 14 in the patent, element 7, asphere |
| 16 | 6.051 | 0.3 | air | 15 in the patent, asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 | 16 in the patent |
| 18 | infinity | 0.448 | air | 17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.30532 | 6.03196E-04 | 6.3423E-03 | -9.72174E-03 | 6.11484E-03 | -2.26515E-03 | 2.21091E-04 | 0 |
| 4 | 58.1709 | -4.25193E-02 | 6.59107E-02 | -5.91249E-02 | 2.82565E-02 | -7.21506E-03 | 7.15565E-04 | 0 |
| 5 | -5.91105 | -1.0034E-01 | 1.19187E-01 | -9.27288E-02 | 5.10058E-02 | -1.59579E-02 | 2.43034E-03 | 0 |
| 6 | -5.82023 | -1.86991E-02 | 3.47875E-02 | -3.37461E-02 | 2.50671E-02 | -1.12741E-02 | 2.02348E-03 | 0 |
| 7 | -99 | -4.31764E-02 | 2.02107E-02 | -7.78648E-02 | 7.66115E-02 | -3.84784E-02 | 7.77245E-03 | 0 |
| 8 | -67.3586 | -3.39999E-02 | 2.82806E-02 | -6.25213E-02 | 5.7029E-02 | -2.33303E-02 | 3.93678E-03 | 0 |
| 9 | -34.2875 | -5.79503E-02 | 5.21786E-02 | -6.55491E-02 | 5.2158E-02 | -1.86763E-02 | 2.41644E-03 | 0 |
| 10 | -0.88338 | -5.18251E-02 | 3.59111E-02 | -5.04804E-02 | 4.3279E-02 | -1.50636E-02 | 1.81523E-03 | 0 |
| 11 | -5.2625 | -2.09645E-02 | -3.17745E-02 | 2.74893E-02 | 3.91643E-03 | -7.41082E-03 | 2.07046E-03 | -1.84476E-04 |
| 12 | -0.82618 | 4.59461E-02 | -6.11074E-02 | 5.30175E-02 | -2.35045E-02 | 6.02808E-03 | -8.14669E-04 | 4.3764E-05 |
| 13 | -7.0708 | 2.55357E-02 | -3.4744E-02 | 1.40896E-02 | -3.2568E-03 | 3.70484E-04 | -1.55394E-05 | -2.74692E-08 |
| 14 | -6.65914 | 2.76443E-02 | -3.9658E-02 | 1.6625E-02 | -3.96122E-03 | 5.5009E-04 | -4.11444E-05 | 1.27412E-06 |
| 15 | -12.5036 | -7.53149E-02 | 7.20264E-03 | 4.36238E-03 | -1.24385E-03 | 1.39735E-04 | -7.44489E-06 | 1.54848E-07 |
| 16 | 0.20415 | -6.62641E-02 | 9.96535E-03 | 7.56385E-04 | -4.48416E-04 | 5.79979E-05 | -3.22535E-06 | 6.69547E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.966 | mm | 0.0199 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
