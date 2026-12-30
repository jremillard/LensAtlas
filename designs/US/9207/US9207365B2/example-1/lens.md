# Miniature camera lens, 4 elements, 4.88 mm, f/2.2

- lens: US9207365B2/example-1
- source: US9207365B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.88
- f_number: 2.2
- half_field_deg: 30.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kabushiki Kaisha Toshiba from the patent "Imaging lens and solid state
imaging device". It has 4 elements and 8 aspheric surfaces. The focal length is 4.88 mm at f/2.2,
with a half field of 30.4 degrees.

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
- Half field: 30.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.12473 | 0.94496 | 1.51956 / 64 | element 1, asphere |
| 2 | 35.44602 | 0.15571 | air | asphere |
| 3 | 5.82115 | 0.48504 | 1.63193 / 23.33 | element 2, asphere |
| 4 | 3.05136 | 0.76322 | air | asphere |
| 5 | -5.54887 | 0.85 | 1.54413 / 55.98 | element 3, asphere |
| 6 | -1.47815 | 0.06849 | air | asphere |
| 7 | 19.78671 | 0.79416 | 1.53438 / 56.2 | element 4, asphere |
| 8 | 1.55091 | 1.23784 | air | asphere |
| 9 | infinity | 0.15 | 1.45844 / 67.83 |  |
| 10 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.9950652 | 1.8367277E-02 | -1.144917E-02 | 1.84325E-03 | -2.37814E-03 | -4.3284E-04 | -3.5181E-04 |
| 2 | -1701.21745 | -6.279352E-02 | -1.766232E-02 | 1.5362595E-02 | -4.12161E-03 | -5.5743E-04 | 0 |
| 3 | 2.992484 | -6.911947E-02 | 1.0362833E-02 | -3.495753E-02 | 5.6227525E-02 | -2.630633E-02 | 4.111307E-03 |
| 4 | -0.259497 | 2.537177E-03 | 5.646072E-03 | -9.33221E-03 | 5.958687E-03 | 7.204493E-03 | -3.47005E-03 |
| 5 | 12.312724 | 6.1258053E-02 | -1.9455E-02 | 1.4163829E-02 | -5.77455E-03 | 3.2433E-04 | 2.46559E-04 |
| 6 | -5.3536684 | -2.292847E-02 | 1.9427301E-02 | 1.74459E-03 | -1.39355E-03 | -2.229E-05 | 2.9414E-05 |
| 7 | 80.986032 | -7.366563E-02 | 7.658314E-03 | 4.073979E-03 | -1.57351E-03 | 1.86398E-04 | -8.22E-06 |
| 8 | -7.16090373 | -5.162849E-02 | 1.3487546E-02 | -3.12376E-03 | 4.11202E-04 | -2.234E-05 | -8.3E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.88 | mm | 0.0195 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints ω = 30.4. It is the half angle: the full field of 61 degrees is usual for
  a telephone camera.
