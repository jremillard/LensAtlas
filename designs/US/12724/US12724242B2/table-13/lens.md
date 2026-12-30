# Camera lens, 8 elements, 11.361 mm, f/1.64

- lens: US12724242B2/table-13
- source: US12724242B2
- example: Table 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.361
- f_number: 1.64
- half_field_deg: 21.57
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAG OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has 8
elements and 4 aspheric surfaces. The focal length is 11.361 mm at f/1.64, with a half field of
21.57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 16.62 behind surface 5, as printed in the patent. The patent counts it from the front of the
  first lens: 21.942 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.565 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -21.942 | air | printed place of the stop |
| 2 | 15.913 | 0.871 | 1.5891 / 61.25 | 1 in the patent, element 1 |
| 3 | 9.438 | 3.529 | air | 2 in the patent |
| 4 | 55.161 | 0.922 | 1.7552 / 27.55 | 3 in the patent, element 2 |
| 5 | 221.022 | 16.037 | air | 4 in the patent |
| 6 | 13.034 | 2.688 | 1.6192 / 63.85 | 5 in the patent, element 3, asphere |
| 7 | -12.369 | 0.199 | air | 6 in the patent, asphere |
| 8 | 21.295 | 0.5 | 1.497 / 81.59 | 7 in the patent, element 4 |
| 9 | -3796.563 | 0.079 | air | 8 in the patent |
| 10 | -341.635 | 7.764 | 1.7618 / 26.61 | 9 in the patent, element 5 |
| 11 | 6.062 | 1.97 | air | 10 in the patent |
| 12 | 25.554 | 2.71 | 1.8513 / 40.1 | 11 in the patent, element 6, asphere |
| 13 | -445.514 | 0.08 | air | 12 in the patent, asphere |
| 14 | 9.087 | 1.01 | 1.734 / 51.49 | 13 in the patent, element 7 |
| 15 | 22.081 | 1.077 | air | 14 in the patent |
| 16 | -19.032 | 0.921 | 2.1042 / 17.02 | 15 in the patent, element 8 |
| 17 | -2545625.146 | 0.198 | air | 16 in the patent |
| 18 | infinity | 0.9 | 1.5168 / 64.21 | 17 in the patent |
| 19 | infinity | 0.199 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 5.3173 | -3.9655E-04 | -1.396E-05 | 7.1421E-07 | -6.8632E-08 | 1.8423E-09 | -4.3182E-11 | 6.0836E-13 |
| 7 | -0.66883 | 2.2442E-04 | -5.4342E-06 | 2.9909E-07 | -2.8813E-08 | 8.2019E-10 | -5.0054E-12 | -8.5748E-14 |
| 12 | 11.023 | 1.618E-03 | 1.1849E-05 | -2.0244E-08 | -1.3678E-08 | -1.2432E-09 | 2.8152E-11 | 2.603E-12 |
| 13 | -88.142 | 1.8916E-03 | 2.6446E-05 | 2.3877E-06 | -2.9583E-08 | -1.5009E-10 | 9.1714E-11 | -2.6529E-12 |

| surface | A18 | A20 |
|---|---|---|
| 6 | 4.0757E-14 | -2.6624E-15 |
| 7 | -6.2726E-15 | -7.049E-17 |
| 12 | -2.9068E-16 | -2.351E-15 |
| 13 | -6.7304E-13 | 3.5102E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.361 | mm | 0.0454 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Corrected on 2026-12-30: the stop is 16.62 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The printed distance of 21.942 leads there, and the picture away from
  its middle is only sharp with the stop at this place, in all examples of the patent. At half to
  two thirds of the field the light spot is now 3 micrometers (rms radius); before, it was 461.
