# Compact projection television lens of three lenses, 105.591 mm F/1.09

- lens: US4690515A/embodiment-1
- source: US4690515A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 105.5912
- f_number: 1.09
- half_field_deg: 28.0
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

- Object at a distance of 1007.7415 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.595 | 23 | 1.49383 | asphere |
| 2 | 755.259 | 50.03 | air | asphere |
| 3 | 194.743 | 11 | 1.59143 |  |
| 4 | -153.513 | 39.88 | air |  |
| 5 | -58.399 | 4 | 1.49383 | asphere |
| 6 | 211.964 | 11.67 | air | asphere |
| 7 | infinity | 11.3 | 1.50701 | front glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.00822051 | -2.97488E-07 | 3.1972E-11 | -1.96955E-14 | 3.76861E-18 |
| 2 | 0 | 1.67317E-07 | 4.0903E-11 | 9.18299E-15 | 2.4862E-18 |
| 5 | -0.142426 | -1.04799E-05 | 4.09255E-09 | 2.76216E-12 | -2.00208E-15 |
| 6 | 0 | -7.66911E-06 | 3.85597E-09 | -7.76261E-13 | -3.21834E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 105.5912 | mm | 0.422 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- The patent prints the magnification as 8, from the tube to the screen. Here the light comes from
  the screen.
- Wavelength: the patent does not say it. The indices are those of the same makers' patent
  US4704009A for 546 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
