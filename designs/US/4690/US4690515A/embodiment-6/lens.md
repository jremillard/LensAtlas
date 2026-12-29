# Compact projection television lens of three lenses, 107.092 mm F/1.07

- lens: US4690515A/embodiment-6
- source: US4690515A
- example: Embodiment 6, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 107.092
- f_number: 1.07
- half_field_deg: 27.6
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

- Object at a distance of 1036.3627 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.108 | 24.75 | 1.49383 | asphere |
| 2 | 534.862 | 50.32 | air | asphere |
| 3 | 129.497 | 13.86 | 1.66152 |  |
| 4 | -341.603 | 39.92 | air |  |
| 5 | -40.519 | 4 | 1.49383 | asphere |
| 6 | infinity | 15 | 1.40000 | cooling liquid |
| 7 | infinity | 11.3 | 1.50701 | front glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.185703 | -1.58529E-07 | 1.02218E-11 | 7.83141E-15 | -2.42171E-18 |
| 2 | 0 | 1.13389E-07 | 9.51142E-11 | -1.67223E-14 | 1.3225E-18 |
| 5 | -0.27748 | 2.29358E-07 | 5.6626E-10 | -6.11644E-13 | 3.78696E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 107.092 | mm | 0.428 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- The patent prints the magnification as 8, from the tube to the screen. Here the light comes from
  the screen.
- Wavelength: the patent does not say it. The indices are those of the same makers' patent
  US4704009A for 546 nm.
- With this magnification the paraxial image lies 11.47 behind the last surface. The table ends at
  11.3. The magnification is printed with few digits, and the best focus of such a fast lens is not
  the paraxial one.
- The table was read by an AI from the text of the patent and traced before it was taken.
