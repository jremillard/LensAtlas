# Eyepiece with one aspheric surface, 10 mm

- lens: US5557463A/embodiment-1
- source: US5557463A
- example: Table 1, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for microscopes and telescopes, by Nikon, made of three lenses. The first lens, next to
the eye, is of glass and has one aspheric surface. It keeps straight lines straight at the edge of
the picture. The table runs from the eye to the image that the objective makes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes 1 - k where others have 1 + K, so K = k - 1.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 3 mm for drawings.
- Half field: 25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -69.9 | 3.2 | 1.670 / 57.5 |  |
| 2 | -9.4 | 0.2 | air | asphere |
| 3 | 11.8 | 5.1 | 1.620 / 60.1 |  |
| 4 | -11.3 | 1 | 1.805 / 25.3 |  |
| 5 | 80.5 | 5.854896 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.57 | -1.8E-05 | -5.3E-07 | -3.2E-09 | -3.3E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.06 | printed | text.md, embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye in front of surface 1. Its distance is not given in the text.
- The table gives a focal length of 10.05 mm; the patent rounds it to 10 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
