# Zoom lens, 7 elements, 39.121 to 101.889 mm, f/4.6 to 8.9

- lens: US5576891A/embodiment-30
- source: US5576891A
- example: Embodiment 30 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.121 to 101.889
- f_number: 4.6 to 8.9
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
2 aspheric surfaces. The focal length is 39.121 to 101.889 mm at f/4.6 to 8.9, with a half field of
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
| 1 | 39.121 | 4.6 | 28.4 | 15.98 | 6.995605 |
| 2 | 63.122 | not given | not given | 7.66 | 30.78624 |
| 3 | 101.889 | 8.9 | 12 | 2.5 | 69.22964 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.368 | 2.16 | 1.56732 / 42.84 | element 1 |
| 2 | 30.65 | 1.94 | air |  |
| 3 | -16.77 | 1.5 | 1.835 / 42.98 | element 2 |
| 4 | 14.901 | 4.19 | 1.58913 / 61.25 | element 3 |
| 5 | -20.709 | 0.57 | air |  |
| 6 | 53.096 | 3.5 | 1.58313 / 59.46 | element 4 |
| 7 | -17.851 | 0.5 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | -103.576 | 3.41 | 1.70154 / 41.15 | element 5 |
| 10 | -20.387 | 2.4 | air | asphere |
| 11 | -13.836 | 1.5 | 1.7433 / 49.22 | element 6 |
| 12 | -3240.648 | 3.06 | air |  |
| 13 | -20.932 | 1.8 | 1.48749 / 70.44 | element 7 |
| 14 | -43.398 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.23581 | 6.59087E-06 | -1.33076E-07 | 3.42072E-09 | -3.50817E-11 |
| 10 | 0.60073 | -1.02256E-05 | -4.96667E-08 | -7.41601E-10 | 2.58173E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.121 | mm | 0.156 | printed | Embodiment 30 in text.md |
| f_2 | focal length | position 2 | 63.122 | mm | 0.252 | printed | Embodiment 30 in text.md |
| f_3 | focal length | position 3 | 101.889 | mm | 0.408 | printed | Embodiment 30 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 6 is printed as 59.096. Used here: 53.096. Then all focal lengths fit within
  0.1 %; as printed they are 7 to 22 % off.
- The table was read by an AI from the text of the patent and traced before it was taken.
