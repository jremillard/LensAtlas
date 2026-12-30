# Camera lens, 7 elements, 24.06 mm, f/1.96

- lens: US7443612B2/embodiment-1
- source: US7443612B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.06
- f_number: 1.96
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Compact large aperture wide-angle lens and
camera including compact large aperture wide-angle lens". It has 7 elements and 4 aspheric surfaces.
The focal length is 24.06 mm at f/1.96, with a half field of 41.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 1.16 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.46 | 0.9 | 1.64769 / 33.8 | element 1 |
| 2 | 102.28 | 0.1 | air |  |
| 3 | 12.57 | 5.02 | 1.883 / 40.8 | element 2 |
| 4 | -21.08 | 0.7 | 1.84666 / 23.8 | element 3 |
| 5 | -332.22 | 2.06 | air |  |
| 6 | 24.5 | 1 | 1.68893 / 31.1 | element 4, asphere |
| 7 | 18.2 | 2.74 | air | asphere |
| 8 | -26.91 | 4 | 1.72916 / 54.7 | element 5 |
| 9 | -10.84 | 1.95 | air |  |
| 10 | -65.91 | 2.8 | 1.49023 / 57.5 | element 6, asphere |
| 11 | -211.14 | 1.48 | air | asphere |
| 12 | -14.65 | 1 | 1.57135 / 53 | element 7 |
| 13 | 284.34 | 7.983953 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1.0867768 | -3.2687899E-04 | -5.1371436E-05 | -1.8183760E-04 | 3.7614388E-05 | -6.1217814E-06 | 3.6482760E-07 | 2.5339980E-08 |
| 7 | -1.1761418 | -5.5296581E-05 | -6.8958799E-05 | 2.8464969E-05 | -3.0841506E-05 | 6.4059405E-06 | -4.5627477E-07 | -7.4763163E-09 |
| 10 | -1.7463096 | 1.7672768E-03 | -1.3697066E-03 | 2.3434066E-04 | -1.4696107E-05 | -2.6726938E-06 | 5.8166307E-07 | -5.1714746E-08 |
| 11 | 0.1897725 | 2.8600006E-03 | -1.6922662E-03 | 3.1371638E-04 | -3.9085035E-05 | 3.1387872E-06 | -2.5929509E-07 | 2.8790162E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -2.9629239E-09 | 1.6193746E-10 | 6.6172998E-12 | 8.3773899E-14 | -1.5306494E-14 | -2.9919374E-15 | -2.8418306E-16 |
| 7 | 3.7589133E-09 | 4.4219682E-11 | -1.3263706E-12 | -7.8275905E-13 | -3.0151401E-14 | -1.5839330E-15 | -2.8333679E-16 |
| 10 | 3.3108816E-09 | -9.3248550E-11 | -5.3821370E-12 | -2.4410086E-13 | 8.9853324E-15 | 1.7469691E-15 | 2.4056375E-16 |
| 11 | -2.3153645E-09 | 6.4159536E-11 | 1.4063930E-12 | 1.2240166E-13 | 2.5193301E-15 | -3.4131672E-15 | -1.5643113E-17 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | -2.3804089E-17 | -1.7565516E-18 | -8.8029849E-20 | 5.4685132E-21 |
| 7 | -2.6700946E-17 | -8.1626512E-19 | -1.1914021E-20 | 6.3534512E-21 |
| 10 | 6.3911149E-18 | 2.8280214E-18 | -1.6309097E-19 | -1.8068655E-20 |
| 11 | 2.6651905E-17 | -1.2726150E-18 | 3.4469932E-20 | -1.0397494E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.06 | mm | 0.0962 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 7.98 | mm | 0.0319 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text puts the stop 0.90 mm in front of surface 6.
