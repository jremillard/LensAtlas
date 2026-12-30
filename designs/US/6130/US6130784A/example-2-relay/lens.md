# Relay lens of a head-worn display, 1:1, NA 0.07

- lens: US6130784A/example-2-relay
- source: US6130784A
- example: Numerical example 2, relay optical system, in text.md
- type: relay lens
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.0
- numerical_aperture: 0.07
- wavelength_um: 0.5876
- reading: AI

## Description

A small relay lens by Olympus for a head-worn display. It throws a picture of the display to a place
in front of the eyepiece prism, at the same size. All four lens faces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.12 from surface 1.
- Stop: not given. Use surface 2. No expected value depends on it.
- Numerical aperture at the object 0.07.
- Field: object heights up to 5.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 9.7 | 24.38 | 1.5254 / 56.2 | coupling block, front face |
| 2 | even asphere | -8.44 | 6 | air | coupling block, back face |
| 3 | sphere | infinity | -7.25 | mirror | mirror at 45 degrees, drawn straight |
| 4 | even asphere | -11.47 | -4.99 | 1.6914 / 49.6 | lens |
| 5 | even asphere | 634.7 | -11.39 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.8574 | -7.2354E-05 | -4.0366E-07 | 0 | 0 |
| 2 | -6.5437 | -2.4067E-04 | 1.5677E-06 | 0 | 0 |
| 4 | -2.9752 | 2.9769E-05 | -1.0828E-07 | 1.0167E-10 | 4.4215E-12 |
| 5 | 804.49 | 8.0968E-05 | 1.0529E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | object at the given distance | -1 |  | 0.025 | printed | text.md, printed without sign |
| image | paraxial image from the last surface | object at the given distance | -11.39 | mm | 0.01 | printed | table of numerical example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A mirror turns the path by 90 degrees behind the first element. It is flat, so the file has the
  path straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
