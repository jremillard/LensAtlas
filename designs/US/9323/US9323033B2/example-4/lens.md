# Camera lens, 19 elements, 1 mm, f/1.66

- lens: US9323033B2/example-4
- source: US9323033B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.66
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 19
elements and 4 aspheric surfaces. The focal length is 1 mm at f/1.66, with a half field of 36.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.1057 | 0.52 | 1.80518 / 25.42 | element 1 |
| 2 | 13.342 | 2.48 | 1.497 / 81.54 | element 2 |
| 3 | -69.2272 | 0.02 | air |  |
| 4 | 21.1449 | 0.96 | 1.497 / 81.54 | element 3 |
| 5 | 176.8167 | 0.02 | air |  |
| 6 | 9.9756 | 1.16 | 1.804 / 46.58 | element 4 |
| 7 | 27.7387 | 0.21 | air |  |
| 8 | 14.0658 | 0.19 | 1.883 / 40.76 | element 5 |
| 9 | 1.8589 | 1.04 | air |  |
| 10 | -6.2508 | 0.17 | 1.883 / 40.76 | element 6 |
| 11 | 8.0439 | 0.02 | air |  |
| 12 | 4.0726 | 1.07 | 1.84661 / 23.78 | element 7 |
| 13 | -4.3605 | 0.18 | 1.83481 / 42.73 | element 8 |
| 14 | 46.813 | 9.65 | air |  |
| 15 | infinity | 0.47 | air | stop |
| 16 | 27.2981 | 0.76 | 1.58313 / 59.46 | element 9, asphere |
| 17 | -6.2869 | 0.24 | air | asphere |
| 18 | -3.7675 | 0.2 | 1.83914 / 43.98 | element 10 |
| 19 | 4.1896 | 0.96 | 1.78572 / 26.26 | element 11 |
| 20 | -9.7904 | 0.73 | air |  |
| 21 | 6.8331 | 0.21 | 1.84248 / 36.63 | element 12 |
| 22 | 4.05 | 1.25 | 1.48814 / 57.22 | element 13 |
| 23 | -9.7759 | 0.35 | air |  |
| 24 | -11.6303 | 0.38 | 1.83846 / 44.14 | element 14 |
| 25 | -27.0751 | 2.47 | air |  |
| 26 | 10.521 | 1.14 | 1.49903 / 63.24 | element 15 |
| 27 | -4.0856 | 0.22 | 1.84493 / 22.76 | element 16 |
| 28 | -13.6321 | 0.12 | air |  |
| 29 | 10.1527 | 1.11 | 1.58313 / 59.46 | element 17, asphere |
| 30 | -5.1888 | 0.35 | air | asphere |
| 31 | -5.6285 | 0.23 | 1.77906 / 50.06 | element 18 |
| 32 | 4.4628 | 1.73 | 1.70842 / 45.48 | element 19 |
| 33 | -5.1446 | 2.39 | air |  |
| 34 | infinity | 4.92 | 1.70155 / 41.1 |  |
| 35 | infinity | 1.58 | 1.51632 / 64 |  |
| 36 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 16 | -15.611728 | -3.2445984E-06 | 4.7714244E-03 | -1.0963357E-03 | 1.3670893E-03 | -3.0336404E-03 | 4.056506E-03 | -3.0641319E-03 |
| 17 | -7.8181158 | 1.5163942E-06 | -3.0949107E-03 | 1.7079119E-03 | -2.9515927E-03 | 3.9508117E-04 | 2.4370121E-03 | -3.0211878E-03 |
| 29 | -5.1502973 | -3.399132E-06 | -5.2633508E-04 | 1.5559759E-03 | -1.0468673E-03 | -3.232249E-04 | 8.2698796E-04 | -4.89069E-04 |
| 30 | -2.2070132 | -4.4430615E-08 | 2.5917074E-04 | -1.1242357E-04 | 6.6731822E-06 | -7.3032429E-06 | 7.7995654E-06 | -3.6643618E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 16 | 8.738373E-04 | 3.7352663E-04 | -1.8841039E-04 | -2.4095616E-04 | 2.4556456E-04 | -8.6189949E-05 | 1.1130998E-05 |
| 17 | 2.6077863E-03 | -2.376947E-03 | 1.9871172E-03 | -1.2593799E-03 | 5.3746149E-04 | -1.3420468E-04 | 1.4617857E-05 |
| 29 | 1.3436386E-04 | 6.5269175E-06 | -3.6196693E-05 | 2.5020038E-05 | -8.9423153E-06 | 1.666616E-06 | -1.2882715E-07 |
| 30 | 9.898459E-09 | 1.0668768E-06 | -6.268203E-07 | 1.5627035E-07 | -8.978797E-09 | -3.4046142E-09 | 5.2046659E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
