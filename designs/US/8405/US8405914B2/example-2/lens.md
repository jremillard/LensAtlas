# Zoom lens, 11 elements, 6.87 to 19.57 mm, f/4.04 to 5.63

- lens: US8405914B2/example-2
- source: US8405914B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.87 to 19.57
- f_number: 4.04 to 5.63
- half_field_deg: 29.6 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 11 elements and 8 aspheric surfaces. The focal length is 6.87 to 19.57 mm at f/4.04 to 5.63,
with a half field of 29.6 to 11.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.87 | 4.04 | 29.6 | 0.45 | 5.07 | 4.512 | 3.282 | 2.809 | 0.576066 |
| 2 | 11.54 | 4.76 | 18.7 | 2.385 | 3.135 | 2.463 | 3.333 | 4.807 | 0.560579 |
| 3 | 19.57 | 5.63 | 11.3 | 4.141 | 1.379 | 0.5 | 3.018 | 7.085 | 0.590139 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.94595 / 18 | element 1 |
| 2 | 17.45 | 1.08 | air |  |
| 3 | infinity | 7.24 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 11.212 | 2.4 | 1.80139 / 45.4 | element 2, asphere |
| 6 | -19.301 | d6 | air | asphere |
| 7 | -19.93 | 0.5 | 1.90366 / 31.3 | element 3 |
| 8 | 9.774 | 0.92 | air |  |
| 9 | -24.206 | 0.5 | 1.72916 / 54.7 | element 4 |
| 10 | 5.522 | 1.16 | 1.94595 / 18 | element 5 |
| 11 | 14.45 | d11 | air |  |
| 12 | infinity | 0.94 | air | stop |
| 13 | 10.943 | 0.9 | 1.80892 / 40.5 | element 6, asphere |
| 14 | 25.943 | d14 | air |  |
| 15 | 8.62 | 1.18 | 1.58313 / 59.4 | element 7, asphere |
| 16 | -95.693 | 1.24 | air |  |
| 17 | 12.19 | 0.55 | 1.90366 / 31.3 | element 8 |
| 18 | 4.705 | 2.1 | 1.497 / 81.6 | element 9 |
| 19 | -10.199 | d19 | air |  |
| 20 | 10.665 | 0.95 | 1.607 / 27 | element 10, asphere |
| 21 | 4.834 | d21 | air | asphere |
| 22 | 10.946 | 1.54 | 1.53048 / 55.7 | element 11, asphere |
| 23 | 12.692 | 2.82 | air | asphere |
| 24 | infinity | 1.1 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.79454E-04 | -4.5363E-06 | 5.85513E-07 | -2.46516E-08 | 4.01958E-10 |
| 6 | 0 | -6.34659E-06 | -5.68418E-06 | 1.19784E-06 | -6.70188E-08 | 1.3468E-09 |
| 13 | 0 | -1.5957E-04 | 3.28915E-05 | -1.19704E-05 | 1.29497E-06 | 0 |
| 15 | 0 | -4.29528E-04 | -5.87287E-06 | 3.90181E-06 | -4.27847E-07 | 0 |
| 20 | 0 | 3.45535E-04 | 7.80149E-05 | -1.23397E-05 | 1.51306E-06 | 0 |
| 21 | 0 | 3.38841E-04 | 1.19397E-04 | -2.88552E-05 | 3.14864E-06 | 0 |
| 22 | 0 | -0.00298757 | 2.95357E-04 | -2.68969E-05 | 1.6383E-06 | -3.59111E-08 |
| 23 | 0 | -0.0056803 | 4.81696E-04 | -4.11415E-05 | 2.32371E-06 | -4.76451E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.87 | mm | 0.0275 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.12 | mm | 0.0165 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 29.6 deg, position 1 | 3.32 | mm | 0.0664 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.54 | mm | 0.0462 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.12 | mm | 0.0165 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 19.57 | mm | 0.0783 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.12 | mm | 0.0165 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the glass of surface 7 is 1.90366; LensAtlas had 1.9036 before, while the
  patent prints 1.90366. The other lenses of the patent use the same glass with this index.
