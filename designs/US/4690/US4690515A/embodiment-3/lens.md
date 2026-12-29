# Compact projection television lens of three lenses, 111.992 mm F/1.06

- lens: US4690515A/embodiment-3
- source: US4690515A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 111.9919
- f_number: 1.06
- half_field_deg: 26.0
- magnification: -0.125
- wavelength_um: 0.546
- reading: AI

## Description

A lens that throws the picture of a cathode ray tube on the screen of a television set, by
Matsushita (Panasonic). It has only three lenses, so it is short: two that collect the light and one
close to the tube that flattens the field. The first and the last lens are plastic aspheres.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 546 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1087.0664 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.514 | 33.6 | 1.49383 | asphere |
| 2 | 760.731 | 48.12 | air | asphere |
| 3 | 141.464 | 9.28 | 1.59143 |  |
| 4 | -1870.233 | 31.82 | air |  |
| 5 | -42.675 | 4 | 1.49383 | asphere |
| 6 | -441.527 | 12.12 | air | asphere |
| 7 | infinity | 11.3 | 1.50701 | front glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.200194 | -1.78061E-07 | -1.59536E-11 | 2.76185E-15 | -3.61813E-18 |
| 2 | 0 | 1.52329E-07 | 5.7802E-11 | -2.43279E-14 | 4.32731E-18 |
| 5 | 0.206888 | -4.09241E-06 | -8.62785E-10 | 1.71913E-15 | 6.53607E-16 |
| 6 | 0 | -4.82831E-06 | 7.43592E-10 | -7.10194E-14 | -3.32847E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 111.9919 | mm | 0.448 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- The patent prints the magnification as 8, from the tube to the screen. Here the light comes from
  the screen.
- Wavelength: the patent does not say it. The indices are those of the same makers' patent
  US4704009A for 546 nm.
- Aspheres: the description of the patent has +1.59536 x 10^-11 for A6 of surface 1 and +2.43279 x
  10^-14 for A8 of surface 2, its claim has both with a minus. Only with the minus does the light on
  the axis meet in one point (blur 0.1 mm instead of 12 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
