# Blue-laser disc objective with a diffractive resin layer, NA 0.85

- lens: US6819491B2/example-1
- source: US6819491B2
- example: Tables 1 and 2 in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.7633
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

A single glass lens by Sony with a thin resin layer on its front. The layer is diffractive and
corrects the color error of the lens, so that the focus stays when the laser changes its wavelength.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices at 405 nm are not in the patent, see the notes.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at 405
  nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4 | 0.1 | 1.535 | resin layer, diffractive, asphere |
| 2 | 1.4 | 1.5 | 1.837 | objective, LAH53, asphere |
| 3 | 4.1 | 0.7 | air | asphere |
| 4 | infinity | 0.1 | 1.6223 | cover layer of the disc |
| 5 | infinity | 0.0058606 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.611 | 9.71E-03 | -1.48E-04 | 9.52E-04 | -5.55E-04 | 0 | 0 | 0 | 0 | 0 |
| 2 | -0.611 | 9.71E-03 | -1.48E-04 | 9.52E-04 | -5.55E-04 | 0 | 0 | 0 | 0 | 0 |
| 3 | -10.5 | -1.46E-02 | -1.15E-02 | 9.7E-03 | 3.92E-03 | -2.46E-03 | -1.88E-03 | -2.77E-04 | 1.19E-03 | -2.97E-04 |

Diffractive terms, in mm of light path at 0.405 µm:

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 1 | -0.0322 | -0.00371 | -0.00135 | 0.000149 |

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
- Misprint corrected: r1 and r2 are 1.40; the patent text has 14.0. With 14.0 the focal length would
  be far from that of the sister examples and nothing is sharp.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.008 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
