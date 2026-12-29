# Projection television lens, 4 lenses, F/1, f = 130.32 mm

- lens: US4733953A/embodiment-1
- source: US4733953A
- example: embodiment 1, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 130.32
- f_number: 1.0
- half_field_deg: 28.0
- magnification: -0.07
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projection television, by Matsushita. It throws the picture of a small, very bright
picture tube onto a large screen; a set has three of them, for red, green and blue. Two of the four
lenses are plastic with aspheric surfaces. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2050.3 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.508 | 30 | 1.49294 / 57 | asphere |
| 2 | -416.197 | 23.39 | air | asphere |
| 3 | -773.49 | 4 | 1.81264 / 25.3 |  |
| 4 | 420.502 | 38.11 | air |  |
| 5 | 146.358 | 23 | 1.68081 / 55.2 |  |
| 6 | -172.647 | 42.44 | air |  |
| 7 | -56.576 | 4 | 1.49294 / 57 | asphere |
| 8 | 332.193 | 11.3 | air | asphere |
| 9 | infinity | 11.3 | 1.50701 | glass of the tube |
| 10 | -2350 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.298371 | -1.13396E-07 | -5.18819E-12 | -3.11515E-15 | -5.31172E-19 |
| 2 | 0 | 7.61591E-08 | -1.19864E-11 | -1.70684E-15 | 1.99136E-19 |
| 7 | -0.609498 | -3.65481E-06 | 1.52899E-09 | -4.3474E-14 | -5.57238E-17 |
| 8 | 0 | -2.26468E-06 | 6.93637E-10 | -5.96819E-14 | -2.25483E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 130.32 | mm | 0.521 | printed | embodiment 1 in text.md |
| magnification | magnification |  | -0.07 |  | 0.00028 | printed | embodiment 1 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 2.02 | printed | embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 1.6 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
