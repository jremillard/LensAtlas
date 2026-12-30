# Zoom lens, 10 elements, 1.2 to 1.89 mm, f/1.82 to 1.9

- lens: US10120171B2/embodiment-3
- source: US10120171B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.2 to 1.89
- f_number: 1.82 to 1.9
- half_field_deg: 88.7 to 86.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and 6 aspheric surfaces. The focal length is 1.2 to 1.89 mm at f/1.82
to 1.9, with a half field of 88.7 to 86.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d20 |
|---|---|---|---|---|---|
| 1 | 1.2 | 1.82 | 88.7 | 11.26 | 1.08 |
| 2 | 1.45 | 1.85 | 88.4 | 7.35 | 1.52 |
| 3 | 1.89 | 1.9 | 86.2 | 3.12 | 2.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.606 | 1.6 | 1.6935 / 53.2 | element 1, asphere |
| 2 | 11.925 | 2.92 | air | asphere |
| 3 | 27.17 | 2.1 | 1.883 / 40.8 | element 2 |
| 4 | 4.368 | 3.33 | air |  |
| 5 | -12.781 | 5.6 | 1.9591 / 17.5 | element 3 |
| 6 | -10.567 | 0.25 | air |  |
| 7 | -9.241 | 2 | 1.6968 / 55.5 | element 4 |
| 8 | -35.6 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | -14.319 | 2.2 | 1.5533 / 71.7 | element 5, asphere |
| 11 | -9.932 | 0.4 | air | asphere |
| 12 | 10.62 | 2.2 | 1.804 / 46.6 | element 6 |
| 13 | -32.86 | 2.3 | air |  |
| 14 | 9.588 | 0.7 | 1.9229 / 18.9 | element 7 |
| 15 | 3.902 | 1.26 | 1.5952 / 67.7 | element 8 |
| 16 | 7.69 | 0.16 | air |  |
| 17 | 6.691 | 2.81 | 1.497 / 81.5 | element 9 |
| 18 | -8.779 | 0.27 | air |  |
| 19 | 53.378 | 1.14 | 1.5533 / 71.7 | element 10, asphere |
| 20 | 331.544 | d20 | air | asphere |
| 21 | infinity | 1.4 | 1.5163 / 64.1 |  |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.22377E-05 | 1.82712E-08 | 2.35765E-13 | -3.37364E-24 |
| 2 | 0 | -3.44432E-05 | -8.97572E-08 | 1.41517E-19 | 0 |
| 10 | 0 | -4.00476E-04 | 4.07202E-05 | -5.55171E-07 | 0 |
| 11 | 0 | 1.69071E-04 | 1.97421E-05 | 9.49605E-07 | 0 |
| 19 | 0 | -9.82864E-05 | 1.23428E-04 | -2.57281E-06 | 0 |
| 20 | 0 | 1.47848E-03 | 1.80671E-04 | 8.11635E-07 | -9.10725E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.2 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 88.7 deg, position 1 | 1.9 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 1.45 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 1.89 | mm | 0.00756 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
