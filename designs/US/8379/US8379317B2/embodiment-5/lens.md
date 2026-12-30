# Zoom lens, 11 elements, 3.987 to 18.122 mm, f/2.61 to 5.46

- lens: US8379317B2/embodiment-5
- source: US8379317B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.987 to 18.122
- f_number: 2.61 to 5.46
- half_field_deg: 46.2 to 11.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 5 aspheric surfaces. The focal length is 3.987 to 18.122 mm at f/2.61 to
5.46, with a half field of 46.2 to 11.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 3.9875 | 2.60838 | 46.1998 | 0.2508 | 23.2415 | 4.3874 | 3.589457 |
| 2 | 8.1352 | 3.50685 | 23.0999 | 1.7775 | 8.3095 | 8.895 | 4.49887 |
| 3 | 18.122 | 5.4593 | 11.55 | 4.8058 | 0.5008 | 20.3693 | 5.578348 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.078 | 3.361 | 1.88467 / 40 | element 1 |
| 2 | 187.678 | d2 | air |  |
| 3 | 243.888 | 0.4 | 1.86731 / 41.6 | element 2 |
| 4 | 8.611 | 3.116 | air |  |
| 5 | 33.441 | 0.5 | 1.69384 / 53.1 | element 3, asphere |
| 6 | 8.225 | 2.693 | air | asphere |
| 7 | 13.744 | 1.386 | 1.96213 / 20.9 | element 4 |
| 8 | 28.069 | d8 | air |  |
| 9 | 7.598 | 1.56 | 1.88723 / 38.8 | element 5 |
| 10 | 96.352 | 0.15 | air |  |
| 11 | 7.916 | 2.04 | 1.772 / 50 | element 6, asphere |
| 12 | -15.524 | 0.008 | 1.56732 / 42.8 | element 7 |
| 13 | -15.524 | 0.3 | 1.92748 / 27 | element 8 |
| 14 | 4.666 | 1.333 | air |  |
| 15 | infinity | 1.975 | air | stop |
| 16 | -5.46 | 0.4 | 1.53704 / 51 | element 9, asphere |
| 17 | -7.881 | 0.1 | air | asphere |
| 18 | 19.662 | 1.366 | 1.48716 / 81.8 | element 10 |
| 19 | -9.922 | d19 | air |  |
| 20 | 11.183 | 1.793 | 1.50177 / 68.8 | element 11 |
| 21 | 133.123 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 4.81915 | -1.52082E-04 | 2.33654E-06 | 5.39756E-08 | -9.02184E-10 |
| 6 | 0 | -3.71267E-04 | -2.17506E-06 | 1.96115E-07 | -3.69473E-09 |
| 11 | 0 | -2.24963E-04 | 1.95144E-06 | -1.85152E-06 | 1.15426E-07 |
| 16 | 0 | 3.66678E-03 | -7.67127E-05 | -2.55219E-06 | 1.02005E-07 |
| 17 | 0 | 3.36746E-03 | -9.35689E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.9875 | mm | 0.0159 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.58967 | mm | 0.0144 | printed | lens table of Embodiment 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 46.1998 deg, position 1 | 3.56 | mm | 0.0712 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 8.1352 | mm | 0.0325 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.49925 | mm | 0.018 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 18.122 | mm | 0.0725 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.57926 | mm | 0.0223 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
