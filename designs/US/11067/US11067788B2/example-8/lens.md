# Three relay lenses in a row of a rigid endoscope, 20 lenses, NA 0.13, with a diffractive surface

- lens: US11067788B2/example-8
- source: US11067788B2
- example: Example 8 in text.md
- type: relay lens, endoscope
- elements: 20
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
using the same". Long rod-like lenses fill most of the tube, so that much light gets through. Three
relays follow each other; the first one has a diffractive surface that corrects color for all three.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ in um).
  A negative C2 focuses.

## System

- Object at a distance of 4 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.13.
- Field: object heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.941 | 23.29 | 1.58913 / 61.14 | element 1 |
| 2 | infinity | 9.11 | air |  |
| 3 | 22.475 | 4.68 | 1.497 / 81.54 | element 2 |
| 4 | -9.312 | 5 | 1.7725 / 49.6 | element 3 |
| 5 | -20.52 | 1.77 | air |  |
| 6 | infinity | 1 | 1.63387 / 23.37 | element 4 |
| 7 | infinity | 1 | 1.69534 / 36.44 | stop, element 5, diffractive |
| 8 | infinity | 1.77 | air |  |
| 9 | 20.52 | 5 | 1.7725 / 49.6 | element 6 |
| 10 | 9.312 | 4.68 | 1.497 / 81.54 | element 7 |
| 11 | -22.475 | 9.11 | air |  |
| 12 | infinity | 23.29 | 1.58913 / 61.14 | element 8 |
| 13 | -19.941 | 4 | air |  |
| 14 | infinity | 4 | air | intermediate image |
| 15 | 19.941 | 23.29 | 1.58913 / 61.14 | element 9 |
| 16 | infinity | 9.11 | air |  |
| 17 | 22.475 | 4.68 | 1.497 / 81.54 | element 10 |
| 18 | -9.312 | 5 | 1.7725 / 49.6 | element 11 |
| 19 | -20.52 | 2.77 | air |  |
| 20 | infinity | 2.77 | air |  |
| 21 | 20.52 | 5 | 1.7725 / 49.6 | element 12 |
| 22 | 9.312 | 4.68 | 1.497 / 81.54 | element 13 |
| 23 | -22.475 | 9.11 | air |  |
| 24 | infinity | 23.29 | 1.58913 / 61.14 | element 14 |
| 25 | -19.941 | 4 | air |  |
| 26 | infinity | 4 | air | intermediate image |
| 27 | 19.941 | 23.29 | 1.58913 / 61.14 | element 15 |
| 28 | infinity | 9.11 | air |  |
| 29 | 22.475 | 4.68 | 1.497 / 81.54 | element 16 |
| 30 | -9.312 | 5 | 1.7725 / 49.6 | element 17 |
| 31 | -20.52 | 2.77 | air |  |
| 32 | infinity | 2.77 | air |  |
| 33 | 20.52 | 5 | 1.7725 / 49.6 | element 18 |
| 34 | 9.312 | 4.68 | 1.497 / 81.54 | element 19 |
| 35 | -22.475 | 9.11 | air |  |
| 36 | infinity | 23.29 | 1.58913 / 61.14 | element 20 |
| 37 | -19.941 | 4 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 7 | -0.0003924335 | 1.30591e-05 | -3.29578e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.002 | printed | Example 8 in text.md |
| image | paraxial image from the last surface | object 4 in front of surface 1 | 4 | mm | 0.02 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams from object heights 0, 1.5 and 3 meet within 0.0002, 0.0202 and 0.0805 (rms) at the image.
- The patent prints a focal length of 910.33. The lens is nearly afocal, so this number says little;
  it belongs to the e line.
- The patent describes the diffractive surface as a thin layer of index 1001 with the radius
  1274101.227 and the terms A4 = -1.30591e-08, A6 = 3.29578e-10. The optical path here is 1000 times
  that shape: C2 = -1000 / (2 radius), C_n = -1000 A_n.
- The table was read by an AI from the text of the patent and traced before it was taken.
