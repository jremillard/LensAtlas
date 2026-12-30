# Zoom lens, 10 elements, 6.4 to 24.064 mm, f/3.64 to 6.1

- lens: US8320051B2/embodiment-5
- source: US8320051B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.4 to 24.064
- f_number: 3.64 to 6.1
- half_field_deg: 34.38 to 8.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 10 elements and 8 aspheric surfaces. The focal length is 6.4 to 24.064 mm at f/3.64 to 6.1,
with a half field of 34.38 to 8.59 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.3999 | 3.64069 | 34.3798 | 0.5 | 9.3334 | 4.4329 | 0.8005 | 2.609918 |
| 2 | 12.4101 | 3.99379 | 17.1899 | 5.4527 | 4.3806 | 2.9745 | 2.259 | 2.619825 |
| 3 | 24.0635 | 6.10093 | 8.59495 | 9.3334 | 0.5 | 1.6 | 3.6335 | 2.609727 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.1464 | 0.52 | 1.92286 / 20.9 | element 1 |
| 2 | 18.0762 | 1.4245 | air |  |
| 3 | infinity | 8.7909 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 11.6286 | 3.2295 | 1.52996 / 55.8 | element 2, asphere |
| 6 | -16.5667 | d6 | air | asphere |
| 7 | -18.0479 | 0.5 | 1.83481 / 42.7 | element 3 |
| 8 | 9.6338 | 0.8376 | air |  |
| 9 | -79.911 | 0.6 | 1.52996 / 55.8 | element 4 |
| 10 | 7.0019 | 0.2817 | air | asphere |
| 11 | 9.8284 | 0.8995 | 1.94595 / 18 | element 5 |
| 12 | 23.9122 | d12 | air |  |
| 13 | 5.9463 | 1.2 | 1.52996 / 55.8 | element 6, asphere |
| 14 | 17.7468 | 0.7 | air | asphere |
| 15 | infinity | d15 | air | stop |
| 16 | 4.6952 | 2.6735 | 1.497 / 81.6 | element 7 |
| 17 | -49.7458 | 0.4 | air |  |
| 18 | 20.6889 | 0.4 | 1.58387 / 30.9 | element 8, asphere |
| 19 | 10.2932 | d19 | air | asphere |
| 20 | -5565.5051 | 0.43 | 1.92286 / 20.9 | element 9 |
| 21 | 7.8057 | 2.18 | air |  |
| 22 | 8.6005 | 1.2939 | 1.52996 / 55.8 | element 10, asphere |
| 23 | 42.7501 | 4.652 | air |  |
| 24 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -6.96141E-05 | 2.09017E-07 | -5.37812E-09 | -5.90342E-10 | 0 |
| 6 | 0 | 1.12338E-04 | 1.03355E-06 | -5.30511E-08 | 2.48002E-10 | 0 |
| 10 | 0 | -7.2632E-04 | 3.8756E-06 | -1.14077E-06 | 4.57706E-08 | 0 |
| 13 | -0.144129 | 2.58044E-04 | 3.9579E-06 | 4.42311E-06 | -2.82711E-07 | 2.75522E-08 |
| 14 | 0 | 6.65022E-04 | 3.459E-05 | -1.46423E-06 | 4.79384E-07 | 0 |
| 18 | 0 | -6.40259E-04 | 5.15963E-05 | -7.67678E-06 | 0 | 0 |
| 19 | 0 | 2.35809E-03 | 1.70471E-04 | 2.48873E-06 | 1.01885E-07 | 0 |
| 22 | 0 | -5.53647E-05 | 6.84823E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3999 | mm | 0.0256 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.6101 | mm | 0.0104 | printed | lens table of Embodiment 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 34.3798 deg, position 1 | 3.8 | mm | 0.076 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 12.4101 | mm | 0.0496 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.6201 | mm | 0.0105 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 24.0635 | mm | 0.0963 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.61014 | mm | 0.012 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
