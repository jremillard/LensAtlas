# Projection television lens corrected for color, with 6 lenses, f = 121.6 mm

- lens: US4815831A/table-9
- source: US4815831A
- example: Table IX, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 121.6
- f_number: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

A fast lens for a projection television, by U.S. Precision Lens. It throws the picture of a small,
very bright picture tube onto a large screen; a set has three of them, for red, green and blue. Most
lenses are plastic with aspheric surfaces. One strong glass lens carries most of the power, so that
warmth hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -419.416 | 8 | 1.491 / 57.2 |  |
| 2 | -430.17 | 87.073 | air | asphere |
| 3 | 105.693 | 22.054 | 1.491 / 57.2 |  |
| 4 | -950.183 | 0.2 | air | asphere |
| 5 | 358.305 | 5.644 | 1.717 / 29.5 |  |
| 6 | 111.913 | 0.25 | air |  |
| 7 | 80.145 | 34.847 | 1.517 / 64.2 |  |
| 8 | -222.07 | 0.258 | air |  |
| 9 | 889.003 | 6 | 1.491 / 57.2 | asphere |
| 10 | infinity | 65.321 | air |  |
| 11 | -52.251 | 2.352 | 1.491 / 57.2 | asphere |
| 12 | infinity | 11.88815 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.3E-07 | -1.22E-12 | 8.4E-16 | 6.5E-21 |
| 4 | 0 | 1.32E-07 | 1.42E-11 | -2.81E-15 | 3.09E-19 |
| 9 | 0 | -9.74E-08 | -5.36E-11 | 5.29E-15 | -1.49E-18 |
| 11 | 0 | -1.07E-06 | 5.34E-10 | -2.06E-13 | 3.88E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 121.6 | mm | 0.486 | printed | Table IX in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant K = 0.01 is printed for three of the four aspheric surfaces, and the text does
  not show for which. It is left out, because it changes nothing that can be seen.
- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 121.6 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
