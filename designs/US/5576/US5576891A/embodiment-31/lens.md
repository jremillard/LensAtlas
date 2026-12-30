# Zoom lens, 7 elements, 39.166 to 101.964 mm, f/4.6 to 8.9

- lens: US5576891A/embodiment-31
- source: US5576891A
- example: Embodiment 31 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.166 to 101.964
- f_number: 4.6 to 8.9
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
3 aspheric surfaces. The focal length is 39.166 to 101.964 mm at f/4.6 to 8.9, with a half field of
28.4 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.166 | 4.6 | 28.4 | 15.68 | 7.149902 |
| 2 | 63.209 | not given | not given | 7.54 | 30.45433 |
| 3 | 101.964 | 8.9 | 12 | 2.5 | 68.01949 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.525 | 2.09 | 1.58144 / 40.89 | element 1 |
| 2 | 33.908 | 1.83 | air |  |
| 3 | -15.646 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 25.854 | 3.19 | 1.58913 / 61.25 | element 3 |
| 5 | -19.888 | 0.7 | air |  |
| 6 | 57.01 | 3.53 | 1.58313 / 59.46 | element 4 |
| 7 | -16.737 | 0.5 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | -195.265 | 3.48 | 1.70154 / 41.15 | element 5, asphere |
| 10 | -20.371 | 1.58 | air | asphere |
| 11 | -16.226 | 1.5 | 1.7433 / 49.22 | element 6 |
| 12 | 639.303 | 3.98 | air |  |
| 13 | -15.753 | 1.8 | 1.5168 / 64.2 | element 7 |
| 14 | -44.861 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.2294 | -5.48964E-06 | -1.09334E-07 | 3.40401E-09 | -4.76263E-11 |
| 9 | -321.6379 | 1.55055E-05 | 2.07266E-07 | -8.23575E-10 | -2.01648E-11 |
| 10 | -0.29321 | 4.36102E-06 | 8.76323E-08 | 5.04052E-10 | -2.95139E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.166 | mm | 0.157 | printed | Embodiment 31 in text.md |
| f_2 | focal length | position 2 | 63.209 | mm | 0.253 | printed | Embodiment 31 in text.md |
| f_3 | focal length | position 3 | 101.964 | mm | 0.408 | printed | Embodiment 31 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 12 is printed as 39.303 and that of surface 4 as 20.854. Used here: 639.303
  and 25.854. The printed condition value (r11 + r12)/(r11 - r12) = -0.950 asks for about 633; with
  both changes all three focal lengths fit within 0.01 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
