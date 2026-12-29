# Projection television lens corrected for color, with 5 lenses, f = 102.4 mm

- lens: US4815831A/table-3
- source: US4815831A
- example: Table III, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102.4
- f_number: 1.1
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
| 1 | infinity | 9.104 | 1.491 / 57.2 |  |
| 2 | -433.416 | 122 | air | asphere |
| 3 | 67.75 | 24.273 | 1.491 / 57.2 |  |
| 4 | -1354.407 | 2.686 | air | asphere |
| 5 | -5885.635 | 7 | 1.589 / 30.8 |  |
| 6 | 147.912 | 0.411 | air |  |
| 7 | 97.363 | 18 | 1.491 / 57.2 | asphere |
| 8 | -168.433 | 55.271 | air |  |
| 9 | -48.009 | 2 | 1.491 / 57.2 | asphere |
| 10 | infinity | 2.053502 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.33 | 1.16E-07 | -1.99E-11 | 4.75E-15 | -3.98E-19 |
| 4 | -0.01 | 3.74E-07 | 7.74E-11 | -1.94E-14 | 2.38E-18 |
| 7 | 0.01 | -1.21E-07 | -2.74E-11 | -4.28E-15 | -1.17E-18 |
| 9 | 0.01 | -4.07E-06 | 2.43E-09 | -6.53E-13 | 8.65E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.4 | mm | 1.21 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 103 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
