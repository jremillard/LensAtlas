# Eyepiece for a camera viewfinder with five-mirror housing, 70 mm, one aspheric lens

- lens: US5313327A/example-1
- source: US5313327A
- example: Example 1, table 1 in text.md
- type: viewfinder
- elements: 1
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
One strongly bent plastic lens with two aspheric sides does it. From the patent "Ocular lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 74.3 from surface 1.
- Stop: surface 3.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.928 | 6.443 | 1.49186 / 57.4 | asphere |
| 2 | 17.303 | 15 | air | asphere |
| 3 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.3805 | 5.02201E-05 | 5.77226E-07 | -3.27165E-09 | 6.74241E-11 |
| 2 | -1.1676 | 1.40336E-04 | 1.35307E-06 | -2.09132E-09 | 3.22754E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70 | mm | 0.28 | printed | head of table 1 |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye | -0.91 | 1/m | 0.06 | printed | head of table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the focusing screen, at the printed distance ds. The mirrors between the screen and
  the lens are left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
