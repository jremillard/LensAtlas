# Compact projection television lens of three lenses, 102.382 mm F/1.03

- lens: US4690515A/embodiment-2
- source: US4690515A
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 102.3821
- f_number: 1.03
- half_field_deg: 28.5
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

- Object at a distance of 992.7704 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.765 | 27.5 | 1.49383 | asphere |
| 2 | 477.615 | 42.9 | air | asphere |
| 3 | 184.134 | 10 | 1.59143 |  |
| 4 | -177.317 | 33.98 | air |  |
| 5 | -40.331 | 4 | 1.49383 | asphere |
| 6 | 1499.777 | 11.45 | air | asphere |
| 7 | infinity | 11.3 | 1.50701 | front glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0264181 | -2.56344E-07 | 1.91073E-11 | -6.35407E-14 | 2.16835E-17 |
| 2 | 0 | 3.84028E-07 | 3.86106E-11 | 1.36346E-14 | 1.89686E-17 |
| 5 | -0.103266 | -6.24963E-06 | 1.50264E-09 | 3.92315E-12 | -2.19525E-15 |
| 6 | 0 | -5.9358E-06 | 3.49243E-09 | -9.4902E-13 | 6.63995E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.3821 | mm | 0.41 | printed | table |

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
