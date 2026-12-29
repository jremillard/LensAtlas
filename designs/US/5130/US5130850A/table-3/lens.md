# Projection television lens, 8 lenses, F/1.19, f = 123.672 mm

- lens: US5130850A/table-3
- source: US5130850A
- example: embodiment 3 (Table 3), in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 123.672
- f_number: 1.19
- half_field_deg: 28.0
- magnification: -0.0986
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

- Object at a distance of 1404.7 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.856 | 16.723 | 1.59162 / 61.3 |  |
| 2 | 1350.186 | 1.178 | air |  |
| 3 | 146.151 | 6.886 | 1.49425 / 55.4 | asphere |
| 4 | 167.972 | 23.744 | air | asphere |
| 5 | -473.44 | 3.935 | 1.62442 / 36.3 |  |
| 6 | 183.152 | 23.53 | air |  |
| 7 | 99.451 | 27.129 | 1.59162 / 61.3 |  |
| 8 | -86.885 | 3.935 | 1.62443 / 36.3 |  |
| 9 | -528.18 | 13.681 | air |  |
| 10 | 155.618 | 16.723 | 1.59162 / 61.3 |  |
| 11 | -747.491 | 32.286 | air |  |
| 12 | -2156.2 | 8.263 | 1.49425 / 55.4 | asphere |
| 13 | -315.759 | 11 | air | asphere |
| 14 | -63.802 | 3.64 | 1.62443 / 36.3 |  |
| 15 | infinity | 14.1 | 1.40196 / 47.6 | cooling liquid |
| 16 | infinity | 14.5 | 1.5398 / 57.3 | tube glass |
| 17 | -550 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 2.026212 | 9.15355E-08 | 5.65962E-11 | 1.66129E-14 | -6.40858E-18 |
| 4 | 1.57228 | 2.68149E-07 | 1.0335E-10 | 1.5866E-14 | -6.02573E-18 |
| 12 | 50 | -1.39937E-06 | -2.13299E-10 | -5.25607E-14 | 3.17716E-18 |
| 13 | 12.089039 | -9.7231E-07 | -2.78515E-10 | -4.74237E-15 | -3.77278E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 123.672 | mm | 1.7 | printed | embodiment 3 (Table 3) in text.md |
| magnification | magnification |  | -0.0986 |  | 0.000394 | printed | embodiment 3 (Table 3) in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.21 | printed | embodiment 3 (Table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length is the one with a flat inside of the tube glass (123.673 mm calculated).
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
