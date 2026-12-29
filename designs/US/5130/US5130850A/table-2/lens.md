# Projection television lens, 8 lenses, F/1.17, f = 158.193 mm

- lens: US5130850A/table-2
- source: US5130850A
- example: embodiment 2 (Table 2), in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 158.193
- f_number: 1.17
- half_field_deg: 23.0
- magnification: -0.051
- wavelength_um: 0.543
- reading: AI

## Description

A lens for a projection television, by Mitsubishi Electric. It throws the picture of a small, very
bright picture tube onto a large screen; a set has three of them, for red, green and blue. Eight
lenses. The glass lenses carry most of the power; two weak plastic lenses with aspheric surfaces
correct the picture, so warmth hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for green light (543 nm); the Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3299.4 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.652 | 20 | 1.59162 / 61.3 |  |
| 2 | 765.56 | 1.38 | air |  |
| 3 | 194.128 | 8.08 | 1.49425 / 55.4 | asphere |
| 4 | 249.007 | 22.116 | air | asphere |
| 5 | infinity | 4.62 | 1.62442 / 36.3 |  |
| 6 | 155.87 | 36.538 | air |  |
| 7 | 117.025 | 32.706 | 1.59162 / 61.3 |  |
| 8 | -107.93 | 4.62 | 1.62443 / 36.3 |  |
| 9 | -6000 | 16.603 | air |  |
| 10 | 204.429 | 16.79 | 1.59162 / 61.3 |  |
| 11 | -816.62 | 45.087 | air |  |
| 12 | 3033.538 | 8.26 | 1.49425 / 55.4 | asphere |
| 13 | -300.742 | 11 | air | asphere |
| 14 | -75 | 3.7 | 1.62443 / 36.3 |  |
| 15 | infinity | 14.5 | 1.40196 / 47.6 | cooling liquid |
| 16 | infinity | 14.5 | 1.5398 / 57.3 | tube glass |
| 17 | -550 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 2.3504 | 7.47775E-08 | 2.00363E-11 | 5.24934E-15 | -9.08616E-19 |
| 4 | 1.404571 | 1.87837E-07 | 3.01928E-11 | 6.90566E-15 | -1.08239E-18 |
| 12 | -3.887842 | -6.34587E-07 | -2.87386E-10 | 5.43357E-15 | -9.69468E-18 |
| 13 | -28.119538 | -6.44782E-07 | -3.40813E-10 | 3.39848E-14 | -9.72607E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 158.193 | mm | 1.42 | printed | embodiment 2 (Table 2) in text.md |
| magnification | magnification |  | -0.051 |  | 0.000204 | printed | embodiment 2 (Table 2) in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.23 | printed | embodiment 2 (Table 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length is the one with a flat inside of the tube glass (158.19 mm calculated).
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
