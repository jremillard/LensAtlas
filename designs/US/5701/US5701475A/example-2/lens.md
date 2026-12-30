# Eyepiece, 11 mm, 50 degrees, one asphere

- lens: US5701475A/example-2
- source: US5701475A
- example: Numerical example 2, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.55922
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
| 1 | -10.932 | 2.84 | 1.49171 / 57.4 | patent surface 7 |
| 2 | -8.648 | 0.2 | air | patent surface 6 |
| 3 | -108.424 | 3.95 | 1.49171 / 57.4 | patent surface 5 |
| 4 | -13 | 0.2 | air | patent surface 4, asphere |
| 5 | 9.687 | 7.45 | 1.51633 / 64.2 | patent surface 3 |
| 6 | -20.175 | 1 | 1.84666 / 23.8 | patent surface 2 |
| 7 | 32.275 | 5.330051 | air | patent surface 1 |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0.0977996 | 5.93159E-05 | 1.04497E-06 | -2.4843E-08 | 1.51438E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.55922 | mm | 0.03467766 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
