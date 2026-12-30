# Eyepiece, 11 mm, 50 degrees, one asphere

- lens: US5701475A/example-1
- source: US5701475A
- example: Numerical example 1, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.54396
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Canon for looking at a small picture at high magnification. A cemented pair and two
single lenses keep the field flat. One surface is aspheric. From the patent "Eyepiece lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Light comes from the side of the eye. The patent lists the surfaces from the picture to the eye,
  so the order is turned round here and all radii and aspheric terms have the other sign.

## System

- Object at infinity.
- Stop: 10.8 in front of surface 1. This is the pupil of the eye.
- Entrance pupil diameter 2.9.
- Half field: 25 degrees.
- Image plane: the paraxial focus for an eye that looks at infinity, calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.615 | 3.95 | 1.51633 / 64.2 | patent surface 7 |
| 2 | -10.214 | 0.2 | air | patent surface 6 |
| 3 | -27.234 | 3.09 | 1.49171 / 57.4 | patent surface 5 |
| 4 | -13 | 0.2 | air | patent surface 4, asphere |
| 5 | 9.55 | 7.42 | 1.51633 / 64.2 | patent surface 3 |
| 6 | -20.535 | 1 | 1.84666 / 23.8 | patent surface 2 |
| 7 | 30.34 | 5.019409 | air | patent surface 1 |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0.1161 | 7.55724E-05 | 6.82558E-07 | -1.78932E-08 | 8E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.54396 | mm | 0.03463188 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
