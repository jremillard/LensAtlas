# Compact projection television lens of three lenses, 107.272 mm F/1.07

- lens: US4690515A/embodiment-7
- source: US4690515A
- example: Embodiment 7, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 107.272
- f_number: 1.07
- half_field_deg: 27.4
- magnification: -0.125
- wavelength_um: 0.546
- reading: AI

## Description

A lens that throws the picture of a cathode ray tube on the screen of a television set, by
Matsushita (Panasonic). It has only three lenses, so it is short: two that collect the light and one
close to the tube that flattens the field. A liquid that cools the tube fills the space in front of
it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 546 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1036.2993 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.279 | 24.75 | 1.49383 | asphere |
| 2 | 933.523 | 53.34 | air | asphere |
| 3 | 121.118 | 13.86 | 1.66152 |  |
| 4 | -549.439 | 35.18 | air |  |
| 5 | -41.337 | 4 | 1.49383 | asphere |
| 6 | infinity | 15 | 1.40000 | cooling liquid |
| 7 | infinity | 11.3 | 1.50701 | front glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.177684 | -1.46766E-07 | 5.59345E-12 | 4.48889E-15 | -2.63074E-18 |
| 2 | 0 | 1.26654E-07 | 6.97637E-11 | -1.88187E-14 | 1.72086E-18 |
| 5 | -0.298233 | -1.11187E-06 | 1.74088E-09 | -1.1104E-12 | 4.17534E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 107.272 | mm | 0.429 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- The patent prints the magnification as 8, from the tube to the screen. Here the light comes from
  the screen.
- Wavelength: the patent does not say it. The indices are those of the same makers' patent
  US4704009A for 546 nm.
- With this magnification the paraxial image lies 11.75 behind the last surface. The table ends at
  11.3. The magnification is printed with few digits, and the best focus of such a fast lens is not
  the paraxial one.
- The table was read by an AI from the text of the patent and traced before it was taken.
