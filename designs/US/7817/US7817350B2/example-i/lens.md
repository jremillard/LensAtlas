# Zoom lens, 6 elements, 4.76 to 16.76 mm, f/3.33 to 5.86

- lens: US7817350B2/example-i
- source: US7817350B2
- example: Example I, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.76 to 16.76
- f_number: 3.33 to 5.86
- half_field_deg: 33.04 to 12.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 6 aspheric surfaces. The focal length is 4.76 to 16.76 mm at f/3.33 to 5.86,
with a half field of 33.04 to 12.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.76 | 3.33 | 33.04 | 15.78 | 2.78 | 5.811864 |
| 2 | 8.71 | 4.22 | 20.75 | 6.63 | 8.38 | 5.384191 |
| 3 | 16.76 | 5.86 | 12.45 | 0.6 | 17.88 | 5.836924 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 314.449 | 1.1 | 1.8047 / 41 | element 1 |
| 2 | 5.283 | 1.671 | air | asphere |
| 3 | 9.276 | 1.972 | 1.9972 / 20.6 | element 2, asphere |
| 4 | 22.774 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.44 | 2.272 | 1.8047 / 41 | element 3, asphere |
| 7 | -7.938 | 0.4 | 1.7552 / 27.5 | element 4 |
| 8 | 3.865 | 0.721 | air |  |
| 9 | 13.259 | 1.012 | 1.52996 / 55.8 | element 5, asphere |
| 10 | -20.207 | d10 | air |  |
| 11 | 18.741 | 1.693 | 1.66547 / 55.2 | element 6, asphere |
| 12 | -29.692 | d12 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.720987 | -3.88747E-04 | 7.58009E-06 | -8.06162E-07 | 3.16173E-08 | -3.99973E-10 |
| 3 | -0.566975 | -5.56062E-05 | 2.02631E-06 | -4.35377E-07 | 2.01018E-08 | -2.67211E-10 |
| 6 | -0.563503 | 1.75494E-04 | 4.60266E-05 | -3.29099E-06 | -5.57532E-07 | 1.26177E-07 |
| 9 | 0 | -5.28657E-04 | 3.31108E-05 | -1.13103E-04 | 4.23084E-05 | -5.54498E-06 |
| 11 | 0 | 3.18445E-04 | -1.71912E-05 | -1.86734E-06 | 1.15958E-07 | -2.13155E-09 |
| 12 | 0 | 8.63194E-04 | -6.45017E-05 | 1.03865E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.76 | mm | 0.019 | printed | lens table of Example I in text.md |
| f_2 | focal length | position 2 | 8.71 | mm | 0.0348 | printed | lens table of Example I in text.md |
| f_3 | focal length | position 3 | 16.76 | mm | 0.067 | printed | lens table of Example I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At position 3 the paraxial focus lies 5.84 mm behind the lens. The printed d12 (2.60) and the
  plates give about 4.07 there, as in the sister examples. The printed focal length follows from the
  table, so one of the other numbers of this position is a misprint that cannot be settled.
- The patent mentions two plane plates in front of the image and gives no dimensions, so the last
  thickness here is longer than the printed d12 (4.34, 3.92, 2.60).
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
