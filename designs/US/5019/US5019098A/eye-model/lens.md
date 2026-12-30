# Model of the human eye

- lens: US5019098A/eye-model
- source: US5019098A
- example: Eye model of FIG. 4, in text.md
- type: eye model
- elements: 2
- surfaces: sphere, conic
- materials: refractive index
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A model of the human eye that looks at a far object, after Navarro and others. The patent uses it to
design lenses for the eye.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image: surface 5, sphere with the radius -12.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.72 | 0.55 | 1.367 | front of the cornea, asphere |
| 2 | 6.5 | 3.05 | 1.337 | back of the cornea |
| 3 | 10.2 | 4 | 1.42 | lens of the eye, asphere |
| 4 | -6 | 16.341 | 1.336 | asphere |
| 5 | -12 |  |  | image |

Materials are given by their refractive index.

| surface | K |
|---|---|
| 1 | -0.26 |
| 3 | -3.1316 |
| 4 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image behind the lens of the eye, on the retina | object at infinity | 16.341 | mm | 0.05 | printed | distance from lens to retina, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The paraxial image lies 0.010 mm from the retina.
- The table was read by an AI from the text of the patent and traced before it was taken.
