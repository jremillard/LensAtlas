# Projection television lens with 7 lenses, two of them plastic, for a curved tube, embodiment 6

- lens: US5572364A/table-2-2
- source: US5572364A
- example: embodiment 6 (Table 2.2), in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 31.0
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

- Object at a distance of 1017.46 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 196.90804 | 10.69 | 1.59161 / 61.3 |  |
| 2 | 457.54365 | 8.55 | air |  |
| 3 | 77.35043 | 6.63 | 1.49425 / 55.4 | asphere |
| 4 | 137.85712 | 14.86 | air | asphere |
| 5 | 179.90838 | 3.23 | 1.62442 / 36.4 |  |
| 6 | 90.38261 | 8.17 | air |  |
| 7 | 74.14915 | 9.56 | 1.59162 / 61.3 |  |
| 8 | 303.97694 | 3.13 | air |  |
| 9 | 283.05781 | 11.05 | 1.51888 / 64.2 |  |
| 10 | -104.11349 | 18.72 | air |  |
| 11 | -111.94447 | 6.53 | 1.49425 / 55.4 | asphere |
| 12 | -67.33752 | 25.01 | air | asphere |
| 13 | -40.7788 | 5.79 | 1.62443 / 36.3 |  |
| 14 | -44.71111 | 8.56 | 1.42609 / 73.2 |  |
| 15 | infinity | 14.1 | 1.5398 / 56.6 |  |
| 16 | -350 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.559922 | -2.23052E-07 | -2.78479E-10 | 2.41274E-13 | -7.3914E-17 |
| 4 | 0.628784 | 2.7176E-07 | -6.81491E-11 | 2.63547E-13 | -3.51497E-17 |
| 11 | 5.125409 | 1.73316E-07 | 8.91542E-10 | 2.62521E-13 | 6.68171E-17 |
| 12 | -2.94098 | -1.35126E-07 | 1.43807E-10 | 7.21082E-13 | -2.2307E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.36 | printed | Table 2.2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field angle of 31 degrees is printed for the fifth embodiment and taken for all five of its
  kind.
- The paraxial image lies 0.28 mm behind the phosphor. Rays further out, which carry most of the
  light, meet closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
