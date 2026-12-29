# Projection lens for a television tube, 93.8 mm, F/1.09

- lens: US4989961A/example-2
- source: US4989961A
- example: example 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 93.8
- f_number: 1.09
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by Pioneer. It throws the picture of a bright one-color tube on a
screen. Three glass kinds, with a cemented pair in the strong group, correct the color errors, and
aspheric plastic lenses do the rest. The last lens closes the cooling liquid in front of the tube.
The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1018.1 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.92 | 14.7 | 1.606 / 51.4 |  |
| 2 | 693.1 | 4.69 | air |  |
| 3 | 78.63 | 10 | 1.490 / 58.2 | asphere |
| 4 | 84.88 | 7.91 | air | asphere |
| 5 | 845.26 | 5 | 1.717 / 29.5 |  |
| 6 | 109.23 | 11.87 | air |  |
| 7 | 83.66 | 4 | 1.717 / 29.5 |  |
| 8 | 59.04 | 25 | 1.697 / 55.5 |  |
| 9 | -146.65 | 23.13 | air |  |
| 10 | -421.32 | 11 | 1.490 / 58.0 | asphere |
| 11 | -121.03 | 34 | air | asphere |
| 12 | -35.59 | 4 | 1.489 / 58.2 | asphere |
| 13 | -70 | 4.7 | 1.437 / 63.8 | cooling liquid, asphere |
| 14 | infinity | 10.3 | 1.540 / 55.0 | front plate of the tube |
| 15 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -7.876E-07 | -5.155E-10 | -6.676E-14 | 4.619E-17 |
| 4 | 0 | -4.768E-07 | -4.809E-10 | -3.521E-14 | 6.055E-17 |
| 10 | 0 | -8.878E-07 | -6.168E-10 | 1.724E-14 | 5.61E-17 |
| 11 | 0 | -4.481E-07 | -1.8E-10 | 3.356E-13 | 1.39E-16 |
| 12 | -1 | 1.212E-06 | -2.01E-09 | 9.898E-13 | -2.475E-16 |
| 13 | -0.5 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 93.8 | mm | 0.38 | printed | example 2 |
| magnification | magnification, image on the tube | object at the distance above | -0.107 |  | 0.001 | printed | example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: its distance is not printed. It is calculated from the printed magnification.
- The thickness of the front plate is missing in the table. Claim 2 has 10.30.
- The outermost 5 to 10 % of the full aperture is not well focused on the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
