# Blue laser disc lens with diffractive grooves, 2.5 mm, NA 0.8

- lens: US6515955B2/embodiment-12
- source: US6515955B2
- example: Embodiment 12 in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- wavelength_um: 0.405
- reading: AI

## Description

A lens by PENTAX Corporation that focuses a blue laser (405 nm) on an optical disc. A thin plastic
plate with fine diffractive grooves stands in front of one glass lens and keeps the focus when the
color of the laser changes; it has no power at the design wavelength. The focal length is 2.5 mm and
the numerical aperture 0.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The Abbe number, where printed, is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 0.405 um, first order. At another wavelength λ the path is φ λ / 0.405 (λ in
  um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 4. This is 2 x 2.5 x 0.8; the patent prints the numerical aperture 0.8 on
  the disc side.
- Field: not given in the text.
- Image plane: the rear face of the cover layer of the disc.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60.974 | 0.5 | 1.6223 | element 1, asphere, diffractive |
| 2 | infinity | 0.5 | air |  |
| 3 | 1.459 | 2.65 | 1.4419 / 95 | element 2, asphere |
| 4 | -2.016 | 0.739 | air | asphere |
| 5 | infinity | 0.6 | 1.6223 | cover layer of the disc |
| 6 | infinity | 0 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -8.3303E-04 | 6.508E-05 | -5.0762E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | -0.65 | 7.2E-04 | -1.93E-04 | 6.89E-05 | -4.8E-05 | 2.103E-04 | -7.2E-05 | 3.05E-07 | 4.475E-06 | -7.329E-07 |
| 4 | 0 | 1.177E-01 | -1.12E-02 | -9.325E-03 | 4.66E-03 | -7.124E-04 | -1.22E-06 | 1.834E-05 | -4.785E-06 | 6.9234E-07 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 1 | -0.005103 | -0.0005184 | 4.05e-05 | -3.159e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.01 | printed | Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The grooves are printed in waves; here they are the optical path in mm at 405 nm (P times the
  wavelength, first order).
- The groove terms and the aspheric terms of the correcting element belong together (r = (n1 -
  n0)/(2 P2 lambda), A_i = lambda/(n1 - n0) P_i): all printed values fit, so the element has no
  power at the design wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.
