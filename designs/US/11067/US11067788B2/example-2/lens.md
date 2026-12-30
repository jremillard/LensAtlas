# Relay lens of a rigid endoscope, 8 lenses, NA 0.12, with a diffractive surface

- lens: US11067788B2/example-2
- source: US11067788B2
- example: Example 2 in text.md
- type: relay lens, endoscope
- elements: 8
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.12
- wavelength_um: 0.5876
- reading: AI

## Description

Relay lens for the tube of a rigid endoscope. It images the small picture made by the objective once
more, in the same size and upside down, further along the tube. By OLYMPUS CORPORATION, from the
patent "Bright relay optical system, and optical system for rigid endoscope and rigid endoscope
using the same". Long rod-like lenses fill most of the tube, so that much light gets through.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ in um).
  A negative C2 focuses.

## System

- Object at a distance of 7 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.12.
- Field: object heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.342 | 21.37 | 1.95906 / 17.47 | element 1 |
| 2 | -91.638 | 0.93 | air |  |
| 3 | -81.086 | 13.86 | 1.497 / 81.54 | element 2 |
| 4 | -7.089 | 10.83 | 1.6727 / 32.1 | element 3 |
| 5 | -16.373 | 1.76 | air |  |
| 6 | infinity | 1 | 1.63387 / 23.37 | element 4 |
| 7 | infinity | 1 | 1.69534 / 36.44 | stop, element 5, diffractive |
| 8 | infinity | 1.76 | air |  |
| 9 | 16.373 | 10.83 | 1.6727 / 32.1 | element 6 |
| 10 | 7.089 | 13.86 | 1.497 / 81.54 | element 7 |
| 11 | 81.086 | 0.93 | air |  |
| 12 | 91.638 | 21.37 | 1.95906 / 17.47 | element 8 |
| 13 | -29.342 | 7 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 7 | -0.0001208213 | 1.70043e-06 | -3.2083e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.002 | printed | Example 2 in text.md |
| image | paraxial image from the last surface | object 7 in front of surface 1 | 7 | mm | 0.02 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams from object heights 0, 1.5 and 3 meet within 0.0002, 0.0040 and 0.0148 (rms) at the image.
- The patent prints a focal length of 7324.68. The lens is nearly afocal, so this number says
  little; it belongs to the e line.
- The patent describes the diffractive surface as a thin layer of index 1001 with the radius
  4138344.045 and the terms A4 = -1.70043e-09, A6 = 3.2083e-11. The optical path here is 1000 times
  that shape: C2 = -1000 / (2 radius), C_n = -1000 A_n.
- The table was read by an AI from the text of the patent and traced before it was taken.
