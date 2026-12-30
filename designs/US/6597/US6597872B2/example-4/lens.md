# Inverted Galilean finder, 2 elements, magnification 0.74

- lens: US6597872B2/example-4
- source: US6597872B2
- example: Example 4 in text.md
- type: viewfinder
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A small finder by Fuji for a camera that is sold with its film, from the patent "Inverted Galilean
finder and camera". A negative lens in front and a positive one at the eye, both of the same
plastic, show the scene upright and 0.74 times as large.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use a pupil of 2 mm at the eye
  for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80 | 1.4 | 1.59 / 30.9 | element 1 |
| 2 | 18.293 | 13.8 | air | asphere |
| 3 | 25.217 | 2.2 | 1.59 / 30.9 | element 2, asphere |
| 4 | 100 | 20 | air | to the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.00414E-05 | -5.02635E-09 | 6.95539E-11 |
| 3 | 0 | -5.16066E-06 | 8.0196E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_g1 | focal length of surfaces 1 to 2 |  | -40.54 | mm | 0.162 | printed | Example 4 in text.md |
| f_g2 | focal length of surfaces 3 to 4 |  | 56.54 | mm | 0.226 | printed | Example 4 in text.md |
| gamma | angular magnification | small angles, seen from 20 mm behind the last surface | 0.74 |  | 0.01 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves the eyepiece with about -1 dioptre.
- The distance of the eye is not printed; 20 mm is assumed. For a far object the table gives a
  magnification of 0.741 there.
- The table was read by an AI from the text of the patent and traced before it was taken.
