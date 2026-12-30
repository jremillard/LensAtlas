# Zoom lens, 7 elements, 39.125 to 101.72 mm, f/4.6 to 8.9

- lens: US5576891A/embodiment-29
- source: US5576891A
- example: Embodiment 29 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.125 to 101.72
- f_number: 4.6 to 8.9
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
2 aspheric surfaces. The focal length is 39.125 to 101.72 mm at f/4.6 to 8.9, with a half field of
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
| 1 | 39.125 | 4.6 | 28.4 | 15.94 | 6.985242 |
| 2 | 63.107 | not given | not given | 7.64 | 30.69822 |
| 3 | 101.72 | 8.9 | 12 | 2.5 | 68.87722 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.267 | 2.16 | 1.58144 / 40.89 | element 1 |
| 2 | 36.47 | 1.78 | air |  |
| 3 | -17.389 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 20.571 | 4.48 | 1.58913 / 61.25 | element 3 |
| 5 | -20.112 | 0.68 | air |  |
| 6 | 57.801 | 3.37 | 1.58313 / 59.46 | element 4 |
| 7 | -19.086 | 0.5 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | -92.285 | 3.4 | 1.70154 / 41.15 | element 5 |
| 10 | -19.919 | 2.35 | air | asphere |
| 11 | -14.06 | 1.5 | 1.7433 / 49.22 | element 6 |
| 12 | -706.221 | 3.14 | air |  |
| 13 | -19.981 | 1.8 | 1.5168 / 64.2 | element 7 |
| 14 | -42.252 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.11658 | -4.73081E-06 | -1.08732E-07 | 4.41677E-09 | -4.33579E-11 |
| 10 | 0.39514 | -9.821E-06 | -5.42638E-08 | -9.14917E-10 | 4.48008E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.125 | mm | 0.157 | printed | Embodiment 29 in text.md |
| f_2 | focal length | position 2 | 63.107 | mm | 0.252 | printed | Embodiment 29 in text.md |
| f_3 | focal length | position 3 | 101.72 | mm | 0.407 | printed | Embodiment 29 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- d4 is printed as 4.84. Used here: 4.48. Then all focal lengths fit within 0.01 %; as printed they
  are 3 to 6 % off. The term B of surface 10 is printed as -5.42638E-7. Used here: -5.42638E-8. Then
  the light on the axis is sharp at all positions; as printed the blur at the telephoto end is 15
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
