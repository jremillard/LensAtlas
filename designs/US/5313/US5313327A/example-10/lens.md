# Eyepiece for a camera viewfinder with five-mirror housing, 70 mm, two lenses

- lens: US5313327A/example-10
- source: US5313327A
- example: Example 10, table 10 in text.md
- type: viewfinder
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 70
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a single-lens reflex camera, by Asahi Kogaku. A roof of mirrors is lighter than a
glass prism, but the light has a longer way through it. So the lens must stand far from the screen.
A negative polycarbonate lens and a positive acrylic lens together also correct the color. From the
patent "Ocular lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 73.2 from surface 1.
- Stop: surface 5.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.298 | 1.916 | 1.58547 / 29.9 | asphere |
| 2 | 11.253 | 0.192 | air |  |
| 3 | 9.52 | 4.694 | 1.49176 / 57.4 |  |
| 4 | 17.319 | 15 | air | asphere |
| 5 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.54205 | 4.63576E-05 | 4.47675E-07 | -1.98793E-09 | 3.9126E-11 |
| 4 | -1.25819 | 1.85109E-04 | 2.18207E-06 | -9.4495E-09 | 6.45228E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70 | mm | 0.28 | printed | head of table 10 |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye | -1.09 | 1/m | 0.06 | printed | head of table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the focusing screen, at the printed distance ds. The mirrors between the screen and
  the lens are left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
