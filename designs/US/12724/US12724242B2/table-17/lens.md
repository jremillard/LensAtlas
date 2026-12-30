# Camera lens, 8 elements, 10.324 mm, f/1.64

- lens: US12724242B2/table-17
- source: US12724242B2
- example: Table 17, TABLE-US-00017 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.324
- f_number: 1.64
- half_field_deg: 27.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAG OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has 8
elements and 4 aspheric surfaces. The focal length is 10.324 mm at f/1.64, with a half field of
27.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 5.787 behind surface 5, as printed in the patent. The patent counts it from the front of the
  first lens: 9.752 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.445 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -9.752 | air | printed place of the stop |
| 2 | 15.235 | 1.3 | 1.5891 / 61.25 | 1 in the patent, element 1 |
| 3 | 6.09 | 0.665 | air | 2 in the patent |
| 4 | 6.872 | 2 | 1.7552 / 27.55 | 3 in the patent, element 2 |
| 5 | 6.631 | 5.677 | air | 4 in the patent |
| 6 | 14.259 | 1.919 | 1.6192 / 63.85 | 5 in the patent, element 3, asphere |
| 7 | -12.944 | 0.2 | air | 6 in the patent, asphere |
| 8 | -43.18 | 6.33 | 1.497 / 81.59 | 7 in the patent, element 4 |
| 9 | -6.956 | 0.05 | air | 8 in the patent |
| 10 | -7.516 | 0.25 | 1.7618 / 26.61 | 9 in the patent, element 5 |
| 11 | -29.156 | 3.439 | air | 10 in the patent |
| 12 | 20.835 | 1.381 | 1.8513 / 40.1 | 11 in the patent, element 6, asphere |
| 13 | 599.901 | 1.45 | air | 12 in the patent, asphere |
| 14 | 10.933 | 4.744 | 1.734 / 51.49 | 13 in the patent, element 7 |
| 15 | 13.833 | 2.271 | air | 14 in the patent |
| 16 | -10.674 | 0.5 | 1.8467 / 23.79 | 15 in the patent, element 8 |
| 17 | -123.659 | 0.2 | air | 16 in the patent |
| 18 | infinity | 0.9 | 1.5168 / 64.21 | 17 in the patent |
| 19 | infinity | 0.2 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 7.1097 | -7.4369E-04 | 1.5427E-05 | -2.448E-06 | -6.1634E-08 | 6.1381E-09 | 2.1801E-11 | -6.4105E-12 |
| 7 | 1.218 | -1.2876E-04 | -1.7511E-05 | 9.1781E-07 | -6.176E-08 | -8.2329E-10 | 2.0855E-11 | 3.982E-12 |
| 12 | 9.2365 | 4.9251E-04 | 4.6603E-06 | 6.8843E-08 | 4.9162E-10 | -1.3981E-10 | 4.3988E-12 | 4.2025E-15 |
| 13 | 82.396 | 7.6077E-04 | 1.3807E-05 | -1.1166E-07 | 6.1183E-09 | 6.6475E-11 | -1.0447E-12 | -1.3425E-13 |

| surface | A18 | A20 |
|---|---|---|
| 6 | -3.6243E-13 | 4.1102E-16 |
| 7 | 1.8157E-14 | -1.4529E-14 |
| 12 | -1.814E-15 | 4.5558E-17 |
| 13 | 3.9939E-16 | 1.704E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.324 | mm | 0.0413 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Corrected on 2026-12-30: the stop is 5.787 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The printed distance of 9.752 leads there, and the picture away from
  its middle is only sharp with the stop at this place, in all examples of the patent. At half to
  two thirds of the field the light spot is now 2.5 micrometers (rms radius); before, it was 137.
