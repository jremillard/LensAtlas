# Eyepiece for a camera viewfinder with five-mirror housing, 70 mm, two lenses

- lens: US5313327A/example-13
- source: US5313327A
- example: Example 13, table 13 in text.md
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

- Object at a distance of 74.2 from surface 1.
- Stop: surface 5.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.491 | 4.112 | 1.49176 / 57.4 | asphere |
| 2 | 28.614 | 0.193 | air |  |
| 3 | 28.057 | 1.914 | 1.58547 / 29.9 |  |
| 4 | 17.305 | 15 | air | asphere |
| 5 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.33877 | 4.99719E-05 | 8.70092E-07 | -8.36353E-09 | 1.32775E-10 |
| 4 | -1.62656 | 1.38578E-04 | 1.8897E-06 | -2.29631E-08 | 6.45557E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70 | mm | 0.28 | printed | head of table 13 |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye | -0.98 | 1/m | 0.06 | printed | head of table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the aspheric terms of surfaces 1 and 4 in exchanged columns. As printed, light
  through the edge of a 4 mm pupil would leave with +1.5 dioptres instead of -1.0. Exchanged, it is
  -1.02 dioptres, and the terms are then like those of the other twelve examples.
- The object is the focusing screen, at the printed distance ds. The mirrors between the screen and
  the lens are left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
