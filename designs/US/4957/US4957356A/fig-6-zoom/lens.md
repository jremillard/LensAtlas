# Zoom objective for a camera finder seen from above, with roof prism

- lens: US4957356A/fig-6-zoom
- source: US4957356A
- example: Numerical Example (FIG. 6)
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom objective for a camera finder with a ground glass on top. A negative and a positive lens
move, a third lens and the roof prism stay. The picture lies on the top face of the prism, and its
scale doubles from one end to the other. By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is probably at the d line (587.6 nm). The patent does not say.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | d2 | d4 |
|---|---|---|
| 1 | 8.62 | 3.28 |
| 2 | 1.36 | 30.93 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.92 | 1.64 | 1.491710 |  |
| 2 | 34.86 | d2 | air |  |
| 3 | 20.26 | 3.82 | 1.491710 |  |
| 4 | -17.99 | d4 | air | asphere |
| 5 | 52.37 | 2.18 | 1.491710 |  |
| 6 | -102.5 | 1.09 | air | asphere |
| 7 | infinity | 35 | 1.491710 | roof prism |

Materials are the index. The patent prints no Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.81E-05 | 2.12E-07 | 1.65E-09 | 1.08E-10 |
| 6 | 0 | 6.46E-05 | 1.57E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance from surface 7 to the picture in the glass | position 1 | 35 | mm | 2 | printed | D 7 of the table, the ground top face |
| image_2 | distance from surface 7 to the picture in the glass | position 2 | 35 | mm | 2 | printed | D 7 of the table, the ground top face |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The picture lies in the glass on the top face of the prism. Our calculation gives 36.6 mm for rays
  near the axis in both positions, so the pairing of the two printed distances is right.
- The roof prism turns the light up by 90 degrees. The table here is unfolded.
- The table was read by an AI from the text of the patent and traced before it was taken.
