# Zoom lens, 10 elements, 1.1 to 1.71 mm, f/1.79 to 1.84

- lens: US10120171B2/embodiment-1
- source: US10120171B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.1 to 1.71
- f_number: 1.79 to 1.84
- half_field_deg: 87.5 to 86.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and 6 aspheric surfaces. The focal length is 1.1 to 1.71 mm at f/1.79
to 1.84, with a half field of 87.5 to 86.3 degrees. The table gives 3 positions.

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
| 1 | 1.1 | 1.79 | 87.5 | 8.76 | 1.2 |
| 2 | 1.41 | 1.81 | 87.4 | 4.62 | 1.75 |
| 3 | 1.71 | 1.84 | 86.3 | 1.96 | 2.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.667 | 1.6 | 1.6935 / 53.2 | element 1, asphere |
| 2 | 8.95 | 3.06 | air | asphere |
| 3 | 15.084 | 2.1 | 1.883 / 40.8 | element 2 |
| 4 | 4.631 | 3.59 | air |  |
| 5 | -15.499 | 4.99 | 1.9591 / 17.5 | element 3 |
| 6 | -10.449 | 0.3 | air |  |
| 7 | -8.476 | 2.57 | 1.6968 / 55.5 | element 4 |
| 8 | -226.259 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | -9.211 | 2.53 | 1.5533 / 71.7 | element 5, asphere |
| 11 | -7.092 | 0.4 | air | asphere |
| 12 | 8.077 | 2.55 | 1.804 / 46.6 | element 6 |
| 13 | -105.426 | 1.77 | air |  |
| 14 | 7.852 | 0.7 | 1.9229 / 18.9 | element 7 |
| 15 | 3.361 | 1.33 | 1.5952 / 67.7 | element 8 |
| 16 | 9.409 | 0.54 | air |  |
| 17 | 14.364 | 1.35 | 1.497 / 81.5 | element 9 |
| 18 | -10.733 | 0.15 | air |  |
| 19 | 114.942 | 1.2 | 1.5533 / 71.7 | element 10, asphere |
| 20 | -11.766 | d20 | air | asphere |
| 21 | infinity | 1.4 | 1.5163 / 64.1 |  |
| 22 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.0018E-05 | 1.82712E-08 | 2.35765E-13 | -3.60209E-24 |
| 2 | 0 | -1.29434E-04 | -8.97572E-08 | 1.32305E-19 | 0 |
| 10 | 0 | -4.2244E-04 | 3.70968E-06 | 8.769E-06 | 0 |
| 11 | 0 | 2.45928E-04 | 3.92513E-05 | 5.47609E-07 | 0 |
| 19 | 0 | -1.2252E-03 | 7.64747E-05 | -3.004E-06 | 0 |
| 20 | 0 | 3.37174E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 87.5 deg, position 1 | 1.9 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 1.41 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 1.71 | mm | 0.00684 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
