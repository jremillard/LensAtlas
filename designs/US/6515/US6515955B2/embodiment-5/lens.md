# Blue laser disc lens with diffractive grooves, 2.5 mm, NA 0.8

- lens: US6515955B2/embodiment-5
- source: US6515955B2
- example: Embodiment 5 in text.md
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
focal length is 2.5 mm and the numerical aperture 0.8.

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
- Entrance pupil diameter: 4. This is 2 x 2.5 x 0.8; the patent prints the numerical aperture 0.8 on
  the disc side.
- Field: not given in the text.
- Image plane: the rear face of the cover layer of the disc.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.48 | 2.6 | 1.44185 / 95 | element 1, asphere, diffractive |
| 2 | -2.182 | 0.7276 | air | asphere |
| 3 | infinity | 0.6 | 1.62231 | cover layer of the disc |
| 4 | infinity | 0 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.65 | 1.82E-03 | -4.3E-04 | 1.7E-04 | -5.68E-06 | -2.94E-05 | 5.25E-05 | -2.482E-05 | 4.62E-06 | -3.47E-07 |
| 2 | 0 | 1.112E-01 | -2.24E-02 | -8.33E-03 | 9.2E-03 | -3.24E-03 | 4.49E-04 | 3.734E-05 | -1.981E-05 | 1.8648E-06 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -0.0062856 | -0.0003645 | -0.000151875 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.01 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The grooves are printed in waves; here they are the optical path in mm at 405 nm (P times the
  wavelength, first order).
- Surface 1: the text prints P4 = -9.0000. The power of ten was lost: with -9.0000 x 10^-1 all rays
  meet within 0.0001 mm, with -9.0 the edge misses by 0.16 mm.
- The distance to the disc is not printed. It was calculated so that the light meets on the rear
  face of the cover layer; real rays then meet there within 0.001 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
