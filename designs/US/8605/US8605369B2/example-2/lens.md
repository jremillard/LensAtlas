# Projection lens, 13 elements, 6.98 mm, f/2.68

- lens: US8605369B2/example-2
- source: US8605369B2
- example: Example 2, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.98
- f_number: 2.68
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Hong Fu Jin Precision Industry from the patent "Projection lens system with
high resolution and compact size". It has 13 elements with 4 aspheric surfaces. The focal length is
6.98 mm at f/2.68.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -142.1265 | 4.090293 | 1.525279 / 55.950760 | asphere |
| 2 | 23.42297 | 13.3142 | air | asphere |
| 3 | 67.07086 | 2.36738 | 1.815999 / 46.571898 |  |
| 4 | 14.32691 | 4.136782 | air |  |
| 5 | 18.17428 | 1.944964 | 1.531131 / 55.753858 | asphere |
| 6 | 13.3652 | 4.843956 | air | asphere |
| 7 | -96.07466 | 2.266589 | 1.8042 / 46.502537 |  |
| 8 | 26.57234 | 1.920898 | air |  |
| 9 | 49.23711 | 7.097836 | 1.805181 / 25.456421 |  |
| 10 | -95.31072 | 0.8063903 | air |  |
| 11 | 68.61087 | 5.11252 | 1.5481 / 45.886233 |  |
| 12 | -45.46443 | 5.149678 | air |  |
| 13 | 281.2653 | 7.417814 | 1.531719 / 48.755584 |  |
| 14 | -27.38266 | 8.920428 | air |  |
| 15 | 31.84056 | 3.31622 | 1.532561 / 45.942878 |  |
| 16 | -10.10198 | 1.800874 | 1.834 / 37.345047 |  |
| 17 | 21.54554 | 0.7624864 | air |  |
| 18 | 14.96408 | 2.890841 | 1.517419 / 52.189002 | stop |
| 19 | -12.90413 | 0.256056 | air |  |
| 20 | 32.80563 | 2.982972 | 1.531722 / 48.854767 |  |
| 21 | -8.423573 | 0.8866409 | 1.701542 / 41.148948 |  |
| 22 | 14.73699 | 0.8969876 | air |  |
| 23 | 23.49188 | 3.856434 | 1.487489 / 70.441128 |  |
| 24 | -16.13902 | 21.21881 | air |  |
| 25 | infinity | 1.05 | 1.516798 / 64.198266 | plane plate |
| 26 | infinity | 1.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.5289199E-05 | -2.2743114E-08 | 9.6480706E-12 | -5.985568E-16 | 1.1031934E-17 | -2.153744E-20 | 1.1265646E-23 |
| 2 | 0 | -2.072531E-05 | 1.034622E-07 | -6.4665438E-12 | -8.9628585E-13 | 7.167733E-16 | 1.5764003E-18 | -1.8233269E-21 |
| 5 | 0 | -1.9648251E-04 | 4.326279E-07 | -1.1243956E-09 | 5.0452097E-12 | 2.2552433E-14 | -4.8455088E-17 | -1.0694673E-18 |
| 6 | 0 | -1.1192903E-04 | -1.7162945E-07 | 4.4433463E-09 | 1.4977246E-11 | -7.9667271E-14 | -4.8827854E-16 | 9.6113294E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.98 | mm | 0.0279 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
