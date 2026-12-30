# Zoom lens, 8 elements, 5.145 to 24.259 mm, f/3.41 to 5.8

- lens: US8488252B2/example-i-lens-table-5
- source: US8488252B2
- example: Example I lens table 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.145 to 24.259
- f_number: 3.41 to 5.8
- half_field_deg: 39.64 to 9.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 5.145 to 24.259 mm at f/3.41 to 5.8,
with a half field of 39.64 to 9.91 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1452 | 3.41052 | 39.6446 | 0.5 | 13.8101 | 1.9866 | 5.6076 | 0.505521 |
| 2 | 11.1816 | 4.22585 | 19.8223 | 6.6859 | 5.3033 | 5.4671 | 5.985 | 0.486701 |
| 3 | 24.2585 | 5.79994 | 9.91115 | 13.0642 | 1.45 | 13.9039 | 2.5132 | 0.490134 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.01161 | 0.7 | 2.14422 / 17.5 | element 1 |
| 2 | 30.29174 | 2.7 | 1.883 / 40.8 | element 2 |
| 3 | -68.93172 | d3 | air | asphere |
| 4 | -29.25016 | 0.9 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.57991 | 1.2935 | air | asphere |
| 6 | 7.75524 | 1.7 | 1.94595 / 18 | element 4 |
| 7 | 15.81911 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.81042 | 2.5 | 1.85976 / 40.6 | element 5, asphere |
| 10 | -18.28238 | 0.4 | 1.84666 / 23.8 | element 6 |
| 11 | 4.1897 | 0.6 | air |  |
| 12 | 29.63278 | 1.7 | 1.883 / 40.8 | element 7 |
| 13 | -13.26513 | d13 | air |  |
| 14 | -100.1702 | 1.8 | 1.58913 / 61.3 | element 8, asphere |
| 15 | -12.44993 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.11763E-05 | 6.04108E-08 | -1.62005E-09 | 1.29352E-11 |
| 4 | 0 | 2.15031E-04 | -2.51196E-06 | 2.01524E-08 | -1.35791E-10 |
| 5 | -4.10516 | 2.58676E-03 | -6.56085E-05 | 2.01499E-06 | -2.78095E-08 |
| 9 | -0.32526 | -2.37329E-04 | 2.53317E-06 | -3.12721E-07 | 2.49143E-07 |
| 14 | 0 | -6.65976E-05 | 2.09044E-05 | -1.09796E-06 | 2.33315E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1452 | mm | 0.0206 | printed | lens table of Example I lens table 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50567 | mm | 0.006 | printed | lens table of Example I lens table 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.6446 deg, position 1 | 3.83 | mm | 0.0766 | printed | lens table of Example I lens table 5 in text.md |
| f_2 | focal length | position 2 | 11.1816 | mm | 0.0447 | printed | lens table of Example I lens table 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.48684 | mm | 0.006 | printed | lens table of Example I lens table 5 in text.md |
| f_3 | focal length | position 3 | 24.2585 | mm | 0.097 | printed | lens table of Example I lens table 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.49053 | mm | 0.0121 | printed | lens table of Example I lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
