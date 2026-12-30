# Catadioptric lens, 9 elements, 24 mm, f/0.7

- lens: US12710628B2/example-1
- source: US12710628B2
- example: Example 1, in text.md
- type: catadioptric lens
- elements: 9
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 0.7
- half_field_deg: 42.04
- wavelength_um: 0.5876
- reading: AI

## Description

A catadioptric lens by Canon from a patent on bright imaging lenses with a folded beam. It has 9
elements and 12 aspheric surfaces. The light is folded between a half mirror and a second mirror
face. The focal length is 24 mm at f/0.7, with a half field of 42.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.04 degrees.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 75.153 | 4 | 1.48749 / 70.2 | element 1 |
| 2 | sphere | 38.626 | 11.54 | air |  |
| 3 | even asphere | -153.438 | 5 | 1.85135 / 40.1 | element 2 |
| 4 | even asphere | -110.398 | 7.34 | air |  |
| 5 | even asphere | 37.919 | 8.54 | 1.4971 / 81.6 | element 3 |
| 6 | even asphere | 903.753 | 7.42 | air |  |
| 7 | sphere | infinity | 5 | air |  |
| 8 | even asphere | -203.188 | 12.06 | 1.59201 / 67 | element 4 |
| 9 | even asphere | -32.219 | 0.7 | air |  |
| 10 | even asphere | -115.357 | 2.4 | 2.00178 / 19.3 | element 5 |
| 11 | even asphere | -617.948 | 3.23 | air |  |
| 12 | even asphere | -74.487 | -3.23 | mirror | element 6 |
| 13 | even asphere | -617.948 | 3.23 | mirror | element 7 |
| 14 | even asphere | -74.487 | 6.46 | 1.59201 / 67 | element 8 |
| 15 | even asphere | -31.878 | 0.7 | air |  |
| 16 | sphere | 70.76 | 5.61 | 1.497 / 81.5 | element 9 |
| 17 | sphere | infinity | 5 | air | to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 6.9031E-06 | -1.18669E-10 | -1.45462E-14 | 1.85849E-15 | -1.90182E-19 |
| 4 | 0 | 1.07004E-05 | -5.16331E-09 | 9.53971E-12 | -6.99885E-15 | 7.47937E-18 |
| 5 | 0 | 6.23717E-06 | -1.03357E-08 | 6.34562E-12 | 3.18774E-14 | -3.17854E-17 |
| 6 | 0 | -8.13525E-07 | -5.00015E-09 | 1.6819E-11 | -1.88163E-14 | 6.32007E-18 |
| 8 | 0 | -1.43963E-05 | -3.55063E-09 | -5.68413E-11 | 1.68695E-13 | -4.12289E-16 |
| 9 | 0 | -1.55561E-06 | 1.0955E-08 | -1.24225E-10 | 2.97939E-13 | -2.92015E-16 |
| 10 | 0 | -1.22186E-05 | 5.22298E-09 | -1.27765E-10 | 1.32336E-13 | -9.94539E-17 |
| 11 | 0 | -1.06247E-05 | -4.24834E-09 | -1.49135E-11 | -3.70202E-14 | 7.22317E-17 |
| 12 | 0 | -6.52096E-06 | 2.60342E-09 | -4.67165E-11 | 6.11641E-14 | -3.22546E-17 |
| 13 | 0 | -1.06247E-05 | -4.24834E-09 | -1.49135E-11 | -3.70202E-14 | 7.22317E-17 |
| 14 | 0 | -6.52096E-06 | 2.60342E-09 | -4.67165E-11 | 6.11641E-14 | -3.22546E-17 |
| 15 | 0 | 3.96573E-07 | -1.25386E-08 | 7.36277E-12 | -4.81591E-15 | -2.78757E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.096 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 5 | mm | 0.02 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
