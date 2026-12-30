# Zoom lens, 10 elements, 6.406 to 24.084 mm, f/3.63 to 6.09

- lens: US8320051B2/embodiment-7
- source: US8320051B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.406 to 24.084
- f_number: 3.63 to 6.09
- half_field_deg: 34.27 to 8.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 10 elements and 7 aspheric surfaces. The focal length is 6.406 to 24.084 mm at f/3.63 to
6.09, with a half field of 34.27 to 8.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.4063 | 3.63058 | 34.2728 | 0.5 | 9.4592 | 4.2114 | 0.8786 | 2.617388 |
| 2 | 12.4305 | 3.97156 | 17.1364 | 5.5164 | 4.4427 | 2.8566 | 2.2335 | 2.635121 |
| 3 | 24.0837 | 6.08893 | 8.5682 | 9.4592 | 0.5 | 1.6 | 3.4901 | 2.623123 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.9043 | 0.48 | 1.92286 / 20.9 | element 1 |
| 2 | 17.8164 | 1.5262 | air |  |
| 3 | infinity | 8.9389 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 11.6156 | 3.2894 | 1.52996 / 55.8 | element 2, asphere |
| 6 | -17.6031 | d6 | air | asphere |
| 7 | -27.903 | 0.5 | 1.90366 / 31.3 | element 3 |
| 8 | 8.2592 | 0.9892 | air |  |
| 9 | -22.5793 | 0.6 | 1.5168 / 64.2 | element 4 |
| 10 | 7.4883 | 1.0131 | 1.94595 / 18 | element 5 |
| 11 | 19.5089 | d11 | air |  |
| 12 | 6.152 | 1.2 | 1.52996 / 55.8 | element 6, asphere |
| 13 | 19.9264 | 0.7 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 4.8072 | 2.8338 | 1.497 / 81.6 | element 7 |
| 16 | -25.6583 | 0.4 | air |  |
| 17 | 22.8937 | 0.4 | 1.58387 / 30.9 | element 8, asphere |
| 18 | 10.3818 | d18 | air | asphere |
| 19 | -40.315 | 0.43 | 1.92286 / 20.9 | element 9 |
| 20 | 8.8463 | 2.1092 | air |  |
| 21 | 9.9038 | 1.3181 | 1.52996 / 55.8 | element 10, asphere |
| 22 | 734.1041 | 4.2928 | air |  |
| 23 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -7.95082E-05 | 2.39014E-07 | -1.79534E-09 | -4.13824E-10 | 0 |
| 6 | 0 | 8.42514E-05 | 1.10963E-06 | -3.90968E-08 | 1.74792E-10 | 0 |
| 12 | -0.292135 | 2.63028E-04 | -2.28617E-05 | 7.86783E-06 | -6.04652E-07 | 3.09217E-08 |
| 13 | 0 | 5.16647E-04 | 2.67263E-06 | 1.92636E-06 | 1.50148E-07 | 0 |
| 17 | 0 | -1.74522E-03 | -7.32413E-06 | 3.88726E-07 | 0 | 0 |
| 18 | 0 | 1.16219E-03 | 1.21059E-04 | 8.54823E-07 | 7.2934E-07 | 0 |
| 21 | 0 | -4.2289E-05 | 1.8988E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.4063 | mm | 0.0256 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.61753 | mm | 0.0105 | printed | lens table of Embodiment 7 in text.md |
| ih_1 | image height of the chief ray, magnitude | 34.2728 deg, position 1 | 3.8 | mm | 0.076 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 12.4305 | mm | 0.0497 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.6353 | mm | 0.0105 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 24.0837 | mm | 0.0963 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.62333 | mm | 0.012 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
