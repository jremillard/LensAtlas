# Projection television lens with 6 lenses, two of them plastic, for a curved tube, embodiment 1

- lens: US5572364A/table-1-1
- source: US5572364A
- example: embodiment 1 (Table 1.1), in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.05
- half_field_deg: 40.0
- wavelength_um: 0.543
- reading: AI

## Description

A lens for a projection television, by Mitsubishi Electric. It throws the picture of a small, very
bright picture tube onto a large screen; a set has three of them, for red, green and blue. Two of
the lenses are plastic with aspheric surfaces, the strong ones are glass, so warmth hardly shifts
the focus. The space between the last lens and the tube is filled with a cooling liquid. The inside
of the tube is curved. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for green light (543 nm); the Abbe number is as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 652.93 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 66.67.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 461.24 | 5 | 1.62443 / 36.4 |  |
| 2 | 170 | 5.51 | air |  |
| 3 | 63.95 | 6 | 1.49425 / 55.4 | asphere |
| 4 | 101.48 | 19.63 | air | asphere |
| 5 | 59.88 | 13.24 | 1.59161 / 61.3 |  |
| 6 | 17721.89 | 7.68 | air |  |
| 7 | 289.45 | 7.49 | 1.59161 / 61.3 |  |
| 8 | -175.78 | 9.99 | air |  |
| 9 | -124.26 | 6 | 1.49425 / 55.4 | asphere |
| 10 | -69.23 | 26.45 | air | asphere |
| 11 | -41.35 | 3.77 | 1.62443 / 36.4 | asphere |
| 12 | -44.77 | 7.1 | 1.42601 / 73.2 |  |
| 13 | infinity | 14.1 | 1.5398 / 56.6 |  |
| 14 | -350 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.528055 | -1.52133E-07 | -1.57891E-09 | 8.39748E-13 | -8.703E-17 |
| 4 | -0.789001 | 5.21906E-07 | -6.95622E-10 | 3.55554E-13 | 1.96557E-16 |
| 9 | 4.919555 | -8.78384E-07 | 1.63899E-09 | 2.79492E-12 | -1.81699E-15 |
| 10 | -3.348428 | -1.349E-07 | 1.3107E-09 | 3.18671E-12 | -1.27421E-15 |
| 11 | 0.414488 | -4.09798E-06 | 7.9301E-09 | -8.29132E-12 | 3.42808E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.117 |  | 0.000468 | printed | text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 1.46 | printed | Table 1.1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. It is calculated from the printed magnification of
  0.117.
- The F-number 1.05 and the field angle of 40 degrees are printed for the first embodiment and taken
  for all four of its kind. The entrance pupil follows from the calculated focal length of 70.00 mm.
- The paraxial image lies 1.1 mm behind the phosphor. Rays further out, which carry most of the
  light, meet closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
