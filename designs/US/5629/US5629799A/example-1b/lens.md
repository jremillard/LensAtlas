# Objective lens for optical discs with a cemented color corrector, 3 mm, NA 0.55

- lens: US5629799A/example-1b
- source: US5629799A
- example: Example 1B in text.md
- type: optical disc objective
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- wavelength_um: 0.78
- reading: AI

## Description

A lens by Asahi Optical that focuses laser light through the cover of an optical disc. A cemented
pair with almost no power in front corrects the colors. The focal length is 3 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, as the patent prints it. The Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.3.
- Half field: 0.7 degrees.
- Image plane: on the last surface.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.74523 / 52.3 |  |
| 2 | -4.4 | 1 | 1.74404 / 26.5 | asphere |
| 3 | infinity | 5 | air |  |
| 4 | 1.894 | 2.2 | 1.49282 / 81.6 | asphere |
| 5 | -4.186 | 1.088 | air | asphere |
| 6 | infinity | 1.2 | 1.57346 | disc |
| 7 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 2.5 | 0 | 0 | 0 | 0 |
| 4 | -0.58 | 7.54E-04 | -3.67E-05 | 2.8E-05 | -3.6E-05 |
| 5 | 0 | 3.25E-02 | -1E-02 | 2E-03 | -1.82E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length of surfaces 1 to 5 |  | 3 | mm | 0.012 | printed | Table 3B in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance between corrector and objective is free, the light is parallel there. 5 mm is used
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
