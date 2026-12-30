# Zoom lens, 6 elements, 3.35 to 6.44 mm, f/2.88 to 4.39

- lens: US6898023B2/table-14
- source: US6898023B2
- example: Table 14, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.35 to 6.44
- f_number: 2.88 to 4.39
- half_field_deg: 30.7 to 15.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nidec Copal Corporation from the patent "Zoom lens". It has 6 elements and 4 aspheric
surfaces. The focal length is 3.35 to 6.44 mm at f/2.88 to 4.39, with a half field of 30.7 to 15.85
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 3.35 | 2.88 | 30.7 | 1 | 5.7 | 3.8 | 1.000123 |
| 2 | 4.75 | 3.53 | 21.5 | 2.977 | 1.423 | 6.1 | 1.000166 |
| 3 | 6.44 | 4.39 | 15.85 | 1.301 | 0.814 | 8.385 | 1.000103 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.895 | 1.25 | 1.50914 / 56.4 | element 1 |
| 2 | 3.451 | 1.7 | air | asphere |
| 3 | infinity | 4.7 | 1.58385 / 30.3 |  |
| 4 | infinity | d4 | air |  |
| 5 | -45 | 1.25 | 1.50914 / 56.4 | element 2 |
| 6 | 45 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 7.694 | 2 | 1.50914 / 56.4 | element 3, asphere |
| 9 | -21.108 | 0.3 | air |  |
| 10 | 7.738 | 2 | 1.48749 / 70.4 | element 4 |
| 11 | -14.932 | 0.8 | air |  |
| 12 | -37.395 | 1.5 | 1.58385 / 30.3 | element 5 |
| 13 | 10.472 | 0.9 | air | asphere |
| 14 | 17.002 | 2 | 1.50914 / 56.4 | element 6, asphere |
| 15 | -59.703 | d15 | air |  |
| 16 | infinity | 1.2 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.447 | -9.2475E-04 | 4.103685E-05 | 2.631008E-06 | -3.26838E-07 |
| 8 | -4.5 | 4.864181E-04 | 6.721384E-05 | -6.822639E-06 | -1.395979E-06 |
| 13 | -11.3 | -7.456721E-05 | -1.48376E-04 | -1.886347E-05 | -9.735793E-07 |
| 14 | -66 | -0.001716089 | -2.455649E-04 | -1.227574E-05 | -9.496339E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.35 | mm | 0.0134 | printed | lens table of Table 14 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Table 14 in text.md |
| f_2 | focal length | position 2 | 4.75 | mm | 0.019 | printed | lens table of Table 14 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | lens table of Table 14 in text.md |
| f_3 | focal length | position 3 | 6.44 | mm | 0.0258 | printed | lens table of Table 14 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | lens table of Table 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
