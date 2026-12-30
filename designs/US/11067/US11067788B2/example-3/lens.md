# Relay lens of a rigid endoscope, 8 lenses, NA 0.13, with a diffractive surface

- lens: US11067788B2/example-3
- source: US11067788B2
- example: Example 3 in text.md
- type: relay lens, endoscope
- elements: 8
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.13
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

- Object at a distance of 6 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.13.
- Field: object heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.735 | 12.28 | 1.69895 / 30.13 | element 1 |
| 2 | 43.745 | 6.27 | air |  |
| 3 | 19.755 | 12.12 | 1.497 / 81.54 | element 2 |
| 4 | -7.194 | 9.5 | 1.7859 / 44.2 | element 3 |
| 5 | -16.546 | 1.67 | air |  |
| 6 | infinity | 1 | 1.63387 / 23.37 | element 4 |
| 7 | infinity | 1 | 1.69534 / 36.44 | stop, element 5, diffractive |
| 8 | infinity | 1.67 | air |  |
| 9 | 16.546 | 9.5 | 1.7859 / 44.2 | element 6 |
| 10 | 7.194 | 12.12 | 1.497 / 81.54 | element 7 |
| 11 | -19.755 | 6.27 | air |  |
| 12 | -43.745 | 12.28 | 1.69895 / 30.13 | element 8 |
| 13 | -18.735 | 6 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 7 | -0.0001775859 | 2.16611e-06 | -7.23326e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.002 | printed | Example 3 in text.md |
| image | paraxial image from the last surface | object 6 in front of surface 1 | 6 | mm | 0.02 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the radius 28155387.954 for the diffractive surface. The decimal point is one
  place off: with 2815538.7954 the image lies at 6.004 (printed 6.00) and the beam on the axis is 50
  times sharper; as printed the image lies at 6.278.
- Beams from object heights 0, 1.5 and 3 meet within 0.0005, 0.0044 and 0.0183 (rms) at the image.
- The patent prints a focal length of 4731.1. The lens is nearly afocal, so this number says little;
  it belongs to the e line.
- The patent describes the diffractive surface as a thin layer of index 1001 with the radius
  2815538.795 and the terms A4 = -2.16611e-09, A6 = 7.23326e-11. The optical path here is 1000 times
  that shape: C2 = -1000 / (2 radius), C_n = -1000 A_n.
- The table was read by an AI from the text of the patent and traced before it was taken.
