# Projection lens, 14 elements, 9.69 mm, f/2

- lens: US7965449B2/example-5
- source: US7965449B2
- example: Table 5 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 9.69
- f_number: 2
- half_field_deg: 50.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 14 elements and 4 aspheric surfaces. The focal length is 9.69 mm at f/2, with a half field of
50.7 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d6 | d9 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 9.69 | infinity | 2 | 50.7 | 19.11 | 19.56 | 0.008743775 |
| 2 | 9.69 | 1200 | 2 | 50.7 | 17.74 | 20.93 | 0.005305194 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.425 | 6.99 | 1.491 / 57.6 | element 1, asphere |
| 2 | -418.207 | 10 | air | asphere |
| 3 | 36.837 | 2.2 | 1.5168 / 64.2 | element 2 |
| 4 | 23.804 | 7.64 | air |  |
| 5 | 132.082 | 1.8 | 1.84666 / 23.8 | element 3 |
| 6 | 17.168 | d6 | air |  |
| 7 | -24.141 | 1.5 | 1.60311 / 60.7 | element 4 |
| 8 | 33.259 | 6 | 1.62004 / 36.3 | element 5 |
| 9 | -34.18 | d9 | air |  |
| 10 | 40.226 | 3.35 | 1.84666 / 23.8 | element 6 |
| 11 | -274.319 | -1 | air |  |
| 12 | infinity | 6.48 | air | stop |
| 13 | 29.113 | 1.2 | 1.804 / 46.6 | element 7 |
| 14 | 17.242 | 8.79 | 1.48749 / 70.4 | element 8 |
| 15 | -23.729 | 1.5 | 1.83481 / 42.7 | element 9 |
| 16 | 25.318 | 0.1 | air |  |
| 17 | 25.406 | 8.01 | 1.5168 / 64.2 | element 10 |
| 18 | -30.116 | 2.33 | air |  |
| 19 | 700.861 | 3.2 | 1.51007 / 56.2 | element 11, asphere |
| 20 | -199.991 | 2.48 | air | asphere |
| 21 | -116.906 | 1.5 | 1.84666 / 23.8 | element 12 |
| 22 | 28.134 | 8.4 | 1.497 / 81.6 | element 13 |
| 23 | -43.413 | 0.4 | air |  |
| 24 | 49.433 | 8.51 | 1.497 / 81.6 | element 14 |
| 25 | -35.443 | 12.2 | air |  |
| 26 | infinity | 26.3 | 1.51633 / 64.1 | glass block or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2 | 1.7410134E-04 | 1.9059695E-05 | -6.0664608E-07 | 3.2295799E-09 | 1.1359322E-10 | -3.4900522E-13 | -1.8909618E-14 | -1.5306522E-16 | -3.6304208E-19 | 7.3147531E-20 | 0 | 0 | 0 | 0 |
| 2 | -4.7978309 | 2.1492956E-04 | 9.754084E-06 | -1.1179819E-07 | -4.8224809E-09 | -6.1257411E-11 | 4.4967065E-13 | 3.886747E-14 | 6.2018531E-16 | 8.2375063E-18 | -4.7029737E-19 | 0 | 0 | 0 | 0 |
| 19 | -1 | 0 | 2.4744871E-05 | -4.5095881E-06 | 1.3202839E-07 | 4.2298399E-08 | -3.1032271E-09 | -3.6449793E-11 | 5.568972E-12 | -1.360601E-14 | 2.3799239E-15 | 4.381364E-16 | 5.5918097E-17 | -6.7447336E-19 | -3.7636315E-19 |
| 20 | -1 | 0 | 3.2854052E-05 | -4.5377385E-06 | 2.875988E-07 | 3.4834088E-09 | 6.8764609E-10 | -2.2900046E-10 | 1.0256457E-11 | 2.263665E-14 | 2.277678E-15 | 1.3873957E-16 | 1.5473371E-18 | 8.6219366E-19 | -1.9601112E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.69 | mm | 0.0388 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 9.69 | mm | 0.0388 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two focus settings: an object at infinity and at 1.2 m. The spaces d6 and d9 change.
- The table was read by an AI from the text of the patent and traced before it was taken.
