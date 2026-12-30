# Blue-laser disc objective with two diffractive resin layers, NA 0.85

- lens: US6819491B2/example-3
- source: US6819491B2
- example: Tables 5 and 6 in text.md (lens unit 35A)
- type: optical disc objective
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.7633
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

A single glass lens by Sony with diffractive resin layers on both faces. Both together correct the
color error, and the picture off the axis is better than with one.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices at 405 nm are not in the patent, see the notes.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at 405 nm, tenth order on surface 1, first order on surface 4. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.454 | 0.1 | 1.535 | resin layer, diffractive, asphere |
| 2 | 1.454 | 1.5 | 1.837 | objective, LAH53, asphere |
| 3 | 4.121 | 0.01 | 1.535 | resin layer, asphere |
| 4 | 4.121 | 0.78 | air | diffractive, asphere |
| 5 | infinity | 0.1 | 1.6223 | cover layer of the disc |
| 6 | infinity | 0.0009064 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.6807 | 1.862E-02 | -7.617E-04 | 2.446E-03 | -7.848E-04 |
| 2 | -0.6807 | 1.862E-02 | -7.617E-04 | 2.446E-03 | -7.848E-04 |
| 3 | -1 | 8.237E-02 | -1.658E-01 | 1.031E-01 | -2.372E-02 |
| 4 | -1 | 8.237E-02 | -1.658E-01 | 1.031E-01 | -2.372E-02 |

Diffractive terms, in mm of light path at 0.405 µm:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -0.01638 | 0.00332 | -0.00174 | 0.000425 | 0 |
| 4 | -0.0643 | -0.04366 | 0.08789 | -0.05465 | 0.01257 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the image | axis | 0.85 |  | 0.005 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the glass (LAH53) but no index. 1.837 for the glass and 1.535 for the resin at
  405 nm were found by tracing: with these the first and the third example are sharp to 0.01 waves.
  Polycarbonate was taken as 1.6223.
- The path terms of surface 1 are ten times the printed ones, because its grating works in the tenth
  order; surface 4 uses the first order.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.010 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
