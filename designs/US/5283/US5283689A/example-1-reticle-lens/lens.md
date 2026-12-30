# Tiny lens that shows the cross of a sight, 10.4 mm

- lens: US5283689A/example-1-reticle-lens
- source: US5283689A
- example: Example 1, in text.md
- type: loupe
- elements: 2
- surfaces: sphere, conic
- materials: refractive index
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A strong little lens in the middle of a flat window. The eye sees through it a cross drawn on a
second window, as if it were far away, and past it the target. Its front is an ellipse.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Light is traced from the eye to the cross, so the cross is the image.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 2 mm
  for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.1 | 1.69 | 1.491 | small lens, side of the eye, asphere |
| 2 | infinity | 7.239 | air |  |
| 3 | infinity | 3 | 1.491 | second window, with the cross on its far side |

Materials are given by their refractive index.

| surface | K |
|---|---|
| 1 | -0.56 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.38 | mm | 0.0415 | printed | Table, text.md: segment lens focal length |
| bf | paraxial image inside the second window |  | 3 | mm | 0.03 | printed | Table, text.md: objective thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the cross is at the rear side of the front window. But the light from the eye
  comes together exactly at its far side (3.00 mm inside the glass), so the cross is taken to be
  there.
- Example 6 is one solid piece and example 2 has a sphere; both follow the same rule and are not
  repeated here.
- The table was read by an AI from the text of the patent and traced before it was taken.
