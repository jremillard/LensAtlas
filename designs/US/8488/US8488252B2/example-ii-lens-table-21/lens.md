# Zoom lens, 8 elements, 5.15 to 24.247 mm, f/3.37 to 6.09

- lens: US8488252B2/example-ii-lens-table-21
- source: US8488252B2
- example: Example II lens table 21, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 24.247
- f_number: 3.37 to 6.09
- half_field_deg: 39.62 to 9.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 5.15 to 24.247 mm at f/3.37 to 6.09,
with a half field of 39.62 to 9.91 degrees. The table gives 3 positions.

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
| 1 | 5.1502 | 3.36799 | 39.6208 | 0.5 | 14.3915 | 1.908 | 5.8392 | 0.522839 |
| 2 | 11.179 | 4.22164 | 19.8104 | 6.7039 | 5.534 | 5.932 | 6.0058 | 0.482901 |
| 3 | 24.2468 | 6.08586 | 9.9052 | 12.2752 | 1.45 | 15.4461 | 2.4937 | 0.493235 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.51541 | 0.7 | 2.14422 / 17.5 | element 1 |
| 2 | 39.51138 | 2.5 | 1.883 / 40.8 | element 2 |
| 3 | -55.00216 | d3 | air | asphere |
| 4 | -23.3642 | 0.9 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.36561 | 0.9678 | air | asphere |
| 6 | 7.68729 | 1.7 | 2.0017 / 20.6 | element 4 |
| 7 | 20.68962 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.79509 | 2.5 | 1.85976 / 40.6 | element 5, asphere |
| 10 | 44.30962 | 0.4 | 1.92286 / 20.9 | element 6 |
| 11 | 4.40867 | 0.6 | air |  |
| 12 | 45.74631 | 1.5 | 1.883 / 40.8 | element 7 |
| 13 | -11.53971 | d13 | air |  |
| 14 | -136.7389 | 1.8 | 1.8042 / 46.5 | element 8, asphere |
| 15 | -15.821 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.24803E-05 | 9.08317E-08 | -2.33945E-09 | 1.85152E-11 |
| 4 | 0 | 2.77065E-04 | -3.77369E-06 | 2.47575E-08 | -8.2856E-11 |
| 5 | -3.36549 | 2.29896E-03 | -4.428E-05 | 1.10735E-06 | -1.73401E-08 |
| 9 | -0.306895 | -2.66342E-04 | -6.16613E-06 | 1.02159E-06 | 2.49143E-07 |
| 14 | 0 | -1.32129E-05 | 8.84512E-06 | -3.60278E-07 | 5.67504E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1502 | mm | 0.0206 | printed | lens table of Example II lens table 21 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.52281 | mm | 0.006 | printed | lens table of Example II lens table 21 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.6208 deg, position 1 | 3.83 | mm | 0.0766 | printed | lens table of Example II lens table 21 in text.md |
| f_2 | focal length | position 2 | 11.179 | mm | 0.0447 | printed | lens table of Example II lens table 21 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.48281 | mm | 0.006 | printed | lens table of Example II lens table 21 in text.md |
| f_3 | focal length | position 3 | 24.2468 | mm | 0.097 | printed | lens table of Example II lens table 21 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.49318 | mm | 0.0121 | printed | lens table of Example II lens table 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
