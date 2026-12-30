# Relay lens of an arthroscope, 1:1, rods with plastic ends

- lens: US6152872A/relay
- source: US6152872A
- example: Table 2 in text.md
- type: endoscope relay
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -73.036
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

Carries the picture along the tube of a throw-away endoscope. Two equal rods of glass, each with a
plastic lens glued to both ends, form the next picture in the same size. Three such modules stand in
a row.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 2.6413 from surface 1.
- Stop: not given. Use surface 4. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.35 | 1.4 | 1.492 / 57.4 | element 1 |
| 2 | infinity | 24 | 1.648 / 33.9 | element 2 |
| 3 | infinity | 1.5 | 1.492 / 57.4 | element 3 |
| 4 | -9.7 | 0.2 | air |  |
| 5 | 9.7 | 1.5 | 1.492 / 57.4 | element 4 |
| 6 | infinity | 24 | 1.648 / 33.9 | element 5 |
| 7 | infinity | 1.4 | 1.492 / 57.4 | element 6 |
| 8 | -7.35 | 2.641359 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | object at 2.6413 mm | -1 |  | 0.01 | printed | symmetric table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2.5 mm from the picture to the first lens and from the last lens to the next
  picture. By the table the magnification is exactly -1 with 2.64 mm on both sides, which is used
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
