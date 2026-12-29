# Projection lens for a television tube, 95.4 mm, F/1.08

- lens: US4989961A/example-1
- source: US4989961A
- example: example 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 95.4
- f_number: 1.08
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

- Object at a distance of 1017.5 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.87 | 18.77 | 1.589 / 61.3 |  |
| 2 | 348.9 | 0.5 | air |  |
| 3 | 92.34 | 11 | 1.490 / 58.2 | asphere |
| 4 | 161.02 | 6.07 | air |  |
| 5 | 1651.22 | 5 | 1.620 / 36.3 |  |
| 6 | 79.23 | 18.01 | air |  |
| 7 | 85.84 | 25 | 1.697 / 55.5 |  |
| 8 | -63.85 | 4 | 1.620 / 36.3 |  |
| 9 | -245.24 | 17.96 | air |  |
| 10 | -1124.63 | 11 | 1.490 / 58.0 |  |
| 11 | -150.31 | 34 | air | asphere |
| 12 | -44.37 | 4 | 1.489 / 58.2 | asphere |
| 13 | -70 | 4.7 | 1.437 / 63.8 | cooling liquid, asphere |
| 14 | infinity | 11.33 | 1.540 / 55.0 | front plate of the tube |
| 15 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.271E-07 | 2.627E-11 | -8.761E-14 | 1.308E-17 |
| 11 | 0 | 4.608E-07 | 3.594E-10 | -2.093E-13 | 1.256E-16 |
| 12 | -1 | -6.849E-07 | 5.611E-10 | -4.159E-13 | 7.521E-17 |
| 13 | -0.5 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 95.4 | mm | 0.38 | printed | example 1 |
| magnification | magnification, image on the tube | object at the distance above | -0.107 |  | 0.001 | printed | example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: its distance is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
