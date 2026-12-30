# Zoom lens, 7 elements, 39.012 to 101.586 mm, f/4.6 to 9.2

- lens: US5576891A/embodiment-4
- source: US5576891A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.012 to 101.586
- f_number: 4.6 to 9.2
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
one aspheric surface. The focal length is 39.012 to 101.586 mm at f/4.6 to 9.2, with a half field of
28.4 to 12 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.012 | 4.6 | 28.4 | 16.44 | 7.450425 |
| 2 | 62.923 | not given | not given | 7.84 | 31.900875 |
| 3 | 101.586 | 9.2 | 12 | 2.5 | 71.434719 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.21 | 2.12 | 1.56732 / 42.84 | element 1 |
| 2 | 46.668 | 1.74 | air |  |
| 3 | -16.094 | 1.5 | 1.835 / 42.98 | element 2 |
| 4 | 16.215 | 0.12 | air |  |
| 5 | 16.72 | 4.45 | 1.58913 / 61.25 | element 3 |
| 6 | -18.435 | 0.1 | air | asphere |
| 7 | 81.333 | 4.47 | 1.58313 / 59.46 | element 4 |
| 8 | -17.868 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -55.016 | 2.84 | 1.70154 / 41.15 | element 5 |
| 11 | -20.78 | 2.6 | air |  |
| 12 | -19.08 | 1.5 | 1.7433 / 49.22 | element 6 |
| 13 | -990.983 | 3.65 | air |  |
| 14 | -16.991 | 1.5 | 1.5168 / 64.2 | element 7 |
| 15 | -42.013 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.17104 | 6.18063E-06 | 1.2153E-07 | 3.50072E-09 | 3.87097E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.012 | mm | 0.156 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 62.923 | mm | 0.252 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 101.586 | mm | 0.406 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With the printed aspheric terms of surface 6 the picture is not sharp. With the signs of both A6
  and A10 changed it is, at all three positions. Two signs are not proven by this alone, so the
  printed values stay.
- The index of element 6 is printed as 1.74300. With 1.74330, the glass of twelve other embodiments,
  all three focal lengths come out to all digits.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
