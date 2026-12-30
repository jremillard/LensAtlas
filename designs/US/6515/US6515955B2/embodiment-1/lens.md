# Blue laser disc lens with diffractive grooves, 2.5 mm, NA 0.6

- lens: US6515955B2/embodiment-1
- source: US6515955B2
- example: Embodiment 1 in text.md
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
- Image plane: the rear face of the cover layer of the disc.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.459 | 1.6 | 1.44185 / 95 | element 1, asphere, diffractive |
| 2 | -3.464 | 1.2494 | air | asphere |
| 3 | infinity | 0.6 | 1.62231 | cover layer of the disc |
| 4 | infinity | 0 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.48 | -7.75717E-03 | 9.00752E-04 | -5.23422E-04 | 8.49317E-04 | -4.86639E-04 |
| 2 | 0 | 3.4618E-02 | 2.37236E-02 | -3.06734E-02 | 1.17906E-02 | -1.67845E-03 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -0.00729 | -0.0006885 | -8.1e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.01 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The grooves are printed in waves; here they are the optical path in mm at 405 nm (P times the
  wavelength, first order).
- The head of table 1 prints 450 nm. The indices and the curves are for 405 nm, and with 405 nm the
  focal length is 2.5 as printed, so 405 nm was taken.
- The distance to the disc is not printed. It was calculated so that the light meets on the rear
  face of the cover layer; real rays then meet there within 0.001 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
