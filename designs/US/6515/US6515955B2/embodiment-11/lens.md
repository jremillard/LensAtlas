# Blue laser disc lens with diffractive grooves, 2.5 mm, NA 0.65

- lens: US6515955B2/embodiment-11
- source: US6515955B2
- example: Embodiment 11 in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- wavelength_um: 0.42
- reading: AI

## Description

A lens by PENTAX Corporation that focuses a blue laser (420 nm) on an optical disc. A thin plastic
plate with fine diffractive grooves stands in front of one glass lens and keeps the focus when the
color of the laser changes; it has no power at the design wavelength. The focal length is 2.5 mm and
the numerical aperture 0.65.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 420 nm. The Abbe number, where printed, is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.42 um, first order. At another wavelength λ the path is φ λ / 0.42 (λ in um). A
  negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 3.25. This is 2 x 2.5 x 0.65; the patent prints the numerical aperture
  0.65 on the disc side.
- Field: not given in the text.
- Image plane: the rear face of the cover layer of the disc.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -97.878 | 0.5 | 1.6166 | element 1, asphere, diffractive |
| 2 | infinity | 0.5 | air |  |
| 3 | 1.567 | 2 | 1.5058 / 81.6 | element 2, asphere |
| 4 | -3.742 | 1.057 | air | asphere |
| 5 | infinity | 0.6 | 1.6166 | cover layer of the disc |
| 6 | infinity | 0 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | -6.9474E-03 | 1.3282E-03 | 0 | 0 | 0 |
| 3 | -0.48 | -3.78E-03 | 3.2E-04 | -5.2E-04 | 4.55E-04 | -1.935E-04 |
| 4 | 0 | 4.433E-02 | 9.025E-03 | -2.34E-02 | 1.04E-02 | -1.604E-03 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -0.00315 | -0.004284 | 0.000819 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.01 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The grooves are printed in waves; here they are the optical path in mm at 420 nm (P times the
  wavelength, first order).
- The grooves are split between two terms: the element has much spherical aberration of its own in
  the grooves and the opposite in the surface.
- The lens glass is given at 420 nm. The printed index is for that wavelength.
- The groove terms and the aspheric terms of the correcting element belong together (r = (n1 -
  n0)/(2 P2 lambda), A_i = lambda/(n1 - n0) P_i): all printed values fit, so the element has no
  power at the design wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.
