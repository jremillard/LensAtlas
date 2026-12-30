# Blue laser disc lens with diffractive grooves, 3 mm, NA 0.5

- lens: US6515955B2/embodiment-2
- source: US6515955B2
- example: Embodiment 2 in text.md
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- wavelength_um: 0.42
- reading: AI

## Description

A lens by PENTAX Corporation that focuses a blue laser (420 nm) on an optical disc. It is one glass
lens; fine diffractive grooves on surface 1 keep the focus when the color of the laser changes. The
focal length is 3 mm and the numerical aperture 0.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 420 nm. The Abbe number, where printed, is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 0.42 um, first order. At another wavelength λ the path is φ λ / 0.42 (λ in um). A negative C2
  focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 3. This is 2 x 3 x 0.5; the patent prints the numerical aperture 0.5 on
  the disc side.
- Field: not given in the text.
- Image plane: the rear face of the cover layer of the disc.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.888 | 1.6 | 1.50579 / 81.6 | element 1, asphere, diffractive |
| 2 | -7.032 | 1.7268 | air | asphere |
| 3 | infinity | 0.6 | 1.61663 | cover layer of the disc |
| 4 | infinity | 0 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.48 | -1.73E-03 | -1.25E-04 | -5.33E-04 | 3.5E-04 | -1.15E-04 |
| 2 | 0 | 1.52E-02 | -5.37E-03 | 3E-03 | -1.82E-03 | 3.33E-04 |

| surface | C2 | C4 |
|---|---|---|
| 1 | -0.00756 | -0.000525 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The grooves are printed in waves; here they are the optical path in mm at 420 nm (P times the
  wavelength, first order).
- The lens glass is given at 420 nm. The printed index is for that wavelength.
- The distance to the disc is not printed. It was calculated so that the light meets on the rear
  face of the cover layer; real rays then meet there within 0.001 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
