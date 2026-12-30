# Endoscope eyepiece with diffractive surfaces, 2 elements, 7.35 mm

- lens: US6469836B1/example-3
- source: US6469836B1
- example: Example 3, table 3
- type: eyepiece
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.35
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece with 34 times magnification for looking at the end of an endoscope's fiber bundle, by
Fuji Photo Optical. Two glass lenses do the work of three because fine rings on one or two of the
surfaces cancel the color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative
  C2 focuses. The patent prints the phase in radians (E, F, G); C = E λ / 2π.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15 | air | eye |
| 2 | 9.0906 | 5.5 | 1.5592 / 53.9 | element 1, diffractive, asphere |
| 3 | -27.0268 | 4.9 | air |  |
| 4 | 4.7619 | 3 | 1.7725 / 49.6 | element 2 |
| 5 | 18.7624 | 0.926896 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -2.1619E-04 | -1.0554E-06 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 2 | -2.3015125E-03 | -4.7697700E-05 | 2.4400147E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.35 | mm | 0.0294 | printed | text of example 1, for all examples |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Only surface 2 has aspheric terms and grooves. Earlier the terms of example 4 stood here by mistake.
- Stop: the eye point, 15 mm in front of the lens.
- That the phase is in radians is not said. It is proven: read so, the focal lengths of examples 2
  to 4 come out within 0.001 mm.
- The printed K is 1 for all surfaces and is read as 1 + K, a sphere with added terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
