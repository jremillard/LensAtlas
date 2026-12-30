# Compact camera zoom, 40 to 60 mm, F/8, example 6

- lens: US4726668A/example-6
- source: US4726668A
- example: Example 6, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 40 to 60
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

A very short zoom lens for compact 35 mm cameras, by Canon. Front and rear part move together, the
middle part with the diaphragm stands still.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The asphere of this patent has terms with even and odd powers of r (A2 to A10). A2 changes the
  focal length.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d2 | d6 | focal length | F-number | half field (deg) | d8 |
|---|---|---|---|---|---|---|
| 1 | 1.7 | 26.8 | 40 | 8 | 28.4 | 5.074714 |
| 2 | 11.46 | 12.7 | 60 | 8 | 19.85 | 19.215665 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.19 | 4.63 | 1.726 / 53.5 | element 1 |
| 2 | 83.6 | d2 | air |  |
| 3 | -32.18 | 2.98 | 1.7552 / 27.5 | element 2 |
| 4 | 49.22 | 5.16 | air |  |
| 5 | 28.72 | 2.97 | 1.6935 / 53.2 | element 3 |
| 6 | -34.4 | d6 | air | stop |
| 7 | -13.3 | 1.09 | 1.6935 / 53.2 | element 4, asphere |
| 8 | -29.41 | d8 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 6.971E-04 | -2.324E-04 | 6.104E-05 | -2.529E-06 | 7.483E-08 | 5.996E-09 | 1.867E-10 | -1.685E-10 | 2.408E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | table |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the diaphragm just behind the second lens unit, without a distance. The last
  surface of that unit is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
