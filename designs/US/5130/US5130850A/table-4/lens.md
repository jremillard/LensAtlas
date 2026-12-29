# Projection television lens, 8 lenses, F/1.19, f = 123.752 mm

- lens: US5130850A/table-4
- source: US5130850A
- example: embodiment 4 (Table 4), in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 123.752
- f_number: 1.19
- half_field_deg: 23.0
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

- Object at a distance of 1406.7 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.384 | 16.723 | 1.59162 / 61.3 |  |
| 2 | 1008.508 | 1.178 | air |  |
| 3 | 143.716 | 6.886 | 1.49425 / 55.4 | asphere |
| 4 | 168.892 | 23.745 | air | asphere |
| 5 | -660.773 | 3.935 | 1.62442 / 36.3 |  |
| 6 | 167.559 | 23.629 | air |  |
| 7 | 99.473 | 24.777 | 1.59162 / 61.3 |  |
| 8 | -85.814 | 3.935 | 1.62443 / 36.3 |  |
| 9 | -526.15 | 13.681 | air |  |
| 10 | 168.08 | 16.723 | 1.59162 / 61.3 |  |
| 11 | -640.64 | 32.413 | air |  |
| 12 | -1111.572 | 8.263 | 1.49425 / 55.4 | asphere |
| 13 | -241.327 | 11 | air | asphere |
| 14 | -62.557 | 3.675 | 1.62443 / 36.3 |  |
| 15 | infinity | 14.1 | 1.40196 / 47.6 | cooling liquid |
| 16 | infinity | 14.5 | 1.5398 / 57.3 | tube glass |
| 17 | -550 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.952598 | 8.4008E-08 | 5.72336E-11 | 1.57689E-14 | -6.97782E-18 |
| 4 | 1.597137 | 2.70261E-07 | 1.02673E-10 | 1.57375E-14 | -7.20617E-18 |
| 12 | 50 | -1.27726E-06 | -1.77772E-10 | -5.52341E-14 | 1.75825E-18 |
| 13 | 9.401122 | -8.4222E-07 | -2.61192E-10 | -2.739E-15 | -5.69991E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 123.752 | mm | 1.7 | printed | embodiment 4 (Table 4) in text.md |
| magnification | magnification |  | -0.0986 |  | 0.000394 | printed | embodiment 4 (Table 4) in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.24 | printed | embodiment 4 (Table 4) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length is the one with a flat inside of the tube glass (123.754 mm calculated).
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
