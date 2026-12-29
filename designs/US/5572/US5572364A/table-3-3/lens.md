# Projection television lens with 8 lenses, two of them plastic, for a curved tube, embodiment 12

- lens: US5572364A/table-3-3
- source: US5572364A
- example: embodiment 12 (Table 3.3), in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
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

- Object at a distance of 1047.44 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.88025 | 19.11 | 1.59161 / 61.3 |  |
| 2 | 198.07112 | 0.1 | air |  |
| 3 | 77.35043 | 6.63 | 1.49425 / 55.4 | asphere |
| 4 | 137.85712 | 13.63 | air | asphere |
| 5 | 158.37837 | 4.8 | 1.62442 / 36.4 |  |
| 6 | 79.55706 | 6.84 | air |  |
| 7 | 66.03712 | 18.36 | 1.59162 / 61.3 |  |
| 8 | -119.2508 | 1.64 | air |  |
| 9 | -242.04558 | 4.8 | 1.62442 / 36.4 |  |
| 10 | 404.20523 | 3.73 | air |  |
| 11 | 213.88618 | 6.92 | 1.51888 / 64.2 |  |
| 12 | -438.83668 | 5.51 | air |  |
| 13 | -111.94447 | 6.53 | 1.49425 / 55.4 | asphere |
| 14 | -67.33752 | 27.7 | air | asphere |
| 15 | -38.2 | 4.5 | 1.62443 / 36.3 |  |
| 16 | -41.8 | 7 | 1.42609 / 73.2 |  |
| 17 | infinity | 14.1 | 1.5398 / 56.6 |  |
| 18 | -350 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.559922 | -2.23052E-07 | -2.78479E-10 | 2.11274E-13 | -7.3914E-17 |
| 4 | 0.628784 | 2.7176E-07 | -6.81491E-11 | 2.63547E-13 | -3.51497E-17 |
| 13 | 5.125409 | 1.73316E-07 | 8.91542E-10 | 2.62521E-13 | 6.88171E-17 |
| 14 | -2.94098 | -1.35126E-07 | 1.43807E-10 | 7.21082E-13 | -2.2307E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.36 | printed | Table 3.3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The paraxial image lies 0.28 mm in front of the phosphor. Rays further out, which carry most of
  the light, meet closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
