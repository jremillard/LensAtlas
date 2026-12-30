# Blue laser disc lens with diffractive grooves, 2.5 mm, NA 0.6

- lens: US6515955B2/embodiment-6
- source: US6515955B2
- example: Embodiment 6 in text.md
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- wavelength_um: 0.405
- reading: AI

## Description

A lens by PENTAX Corporation that focuses a blue laser (405 nm) on an optical disc. It is one glass
lens; fine diffractive grooves on surface 1 keep the focus when the color of the laser changes. The
focal length is 2.5 mm and the numerical aperture 0.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number, where printed, is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.405 um, first order. At another wavelength λ the path is φ λ / 0.405 (λ in um). A
  negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 3. This is 2 x 2.5 x 0.6; the patent prints the numerical aperture 0.6 on
  the disc side.
- Field: not given in the text.
- Image plane: the surface of the disc, at the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.459 | 1.8 | 1.44185 / 95 | element 1, asphere, diffractive |
| 2 | -3.428 | 1.4916 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.48 | 2E-03 | 1.35E-05 | -1E-03 | 1.6E-04 | -2.2865E-04 |
| 2 | 0 | 1.133E-01 | -8.66E-02 | 3.79E-02 | -9.34E-03 | 9.748E-04 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -0.010125 | -0.000567 | -0.0002025 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.01 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The grooves are printed in waves; here they are the optical path in mm at 405 nm (P times the
  wavelength, first order).
- This lens is for a disc without a cover layer on the side of the lens. The distance to the disc is
  not printed; the last thickness is the paraxial focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
