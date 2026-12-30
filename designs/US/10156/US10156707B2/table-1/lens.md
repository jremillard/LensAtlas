# Zoom lens, 8 elements, 4.63 to 34.92 mm, f/3.82 to 6.83

- lens: US10156707B2/table-1
- source: US10156707B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.63 to 34.92
- f_number: 3.82 to 6.83
- half_field_deg: 42.09 to 6.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 8 elements and 7 aspheric surfaces. The focal length is 4.63 to
34.92 mm at f/3.82 to 6.83, with a half field of 42.09 to 6.64 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 3.81952 | 42.0921 | 0.4 | 9.94216 | 4.9844 | 2.64064 | 0.419848 |
| 2 | 9.1 | 5.20872 | 25.2992 | 1.99608 | 5.13205 | 9.29684 | 2.89064 | 0.419748 |
| 3 | 17.69999 | 6.08863 | 12.9558 | 7.53964 | 2.83585 | 11.57322 | 3.8161 | 0.419734 |
| 4 | 34.91999 | 6.82898 | 6.63865 | 12.05887 | 0.59009 | 14.20962 | 3.56545 | 0.419913 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.1335 | 0.4 | 1.84666 / 23.8 | element 1 |
| 2 | 10.8229 | 2.4 | 1.62263 / 58.19 | element 2 |
| 3 | -181.0268 | d3 | air | asphere |
| 4 | -74.4862 | 0.3 | 1.83481 / 42.73 | element 3 |
| 5 | 4.8217 | 1.85 | air |  |
| 6 | -38.6322 | 0.7 | 1.53113 / 55.9 | element 4, asphere |
| 7 | 8.2801 | 0.1 | air | asphere |
| 8 | 7.4753 | 1.05 | 1.94595 / 17.98 | element 5 |
| 9 | 17.5 | d9 | air |  |
| 10 | infinity | 0.2 | air | stop |
| 11 | 3.8315 | 2 | 1.58913 / 61.24 | element 6, asphere |
| 12 | -8.3456 | 0.2 | air | asphere |
| 13 | 357.208 | 1.1 | 1.63494 / 23.96 | element 7 |
| 14 | 4.7701 | d14 | air | asphere |
| 15 | 25.4371 | 1.3 | 1.53113 / 55.9 | element 8, asphere |
| 16 | -39.4019 | d16 | air |  |
| 17 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 18 | infinity | 0.39 | air |  |
| 19 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.29719E-05 | 3.61922E-08 | 0 | 0 |
| 6 | 0 | -2.1588E-03 | 3.12591E-05 | 1.07858E-05 | -3.73219E-07 |
| 7 | 0 | -2.41357E-03 | 1.54254E-04 | 4.62223E-07 | 0 |
| 11 | 0 | -5.32252E-04 | 0 | 0 | 0 |
| 12 | 0 | 3.34168E-03 | -1.128E-04 | 0 | 0 |
| 14 | 4.5071 | -3.1512E-03 | -2.67555E-04 | -9.7394E-05 | 0 |
| 15 | 0 | 8.84897E-05 | 8.14627E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.41999 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.0921 deg, position 1 | 3.3 | mm | 0.066 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 9.1 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.41999 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 17.69999 | mm | 0.0708 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.41997 | mm | 0.00885 | printed | lens table of Table 1 in text.md |
| f_4 | focal length | position 4 | 34.91999 | mm | 0.14 | printed | lens table of Table 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.41994 | mm | 0.0175 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
