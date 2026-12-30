# Viewfinder, 0.34 times

- lens: US6144502A/example-5
- source: US6144502A
- example: Numerical Example 5 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon for a digital or video camera. Fine diffractive grooves on the first and on
the last lens surface correct the colors of a finder made of plastic lenses and two prisms.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ in um).
  A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 1 mm for drawings.
- Half field: 29 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.833 | 1.3 | 1.49171 / 57.4 | element 1, asphere, diffractive |
| 2 | 5.239 | 7.4 | air |  |
| 3 | 14.313 | 3.7 | 1.49171 / 57.4 | element 2, asphere |
| 4 | -4.576 | 1.1 | air | asphere |
| 5 | infinity | 13.69 | 1.5247 / 56.2 | element 3 |
| 6 | -20 | 2.5 | air |  |
| 7 | infinity | 24 | 1.5709 / 33.8 | plate or prism, drawn straight |
| 8 | infinity | 0.7 | air |  |
| 9 | 18.52 | 2.35 | 1.49171 / 57.4 | element 4, asphere |
| 10 | -21.979 | 15 | air | diffractive |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.603204 | 7.866E-04 | 1.479E-04 | 0 |
| 3 | -22.2453 | 1.96097E-04 | -3.97632E-05 | 1.67558E-06 |
| 4 | -0.698645 | 5.64056E-04 | -2.23308E-05 | 5.27199E-06 |
| 9 | 0.10253 | -8.46894E-05 | -2.01808E-07 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | 0.0166027 | -0.00149828 | 9.35684e-05 |
| 10 | -0.0029038 | 5.27868e-05 | -9.74562e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| power_ratio | power of the grooves on surface 10 divided by the power of the eyepiece (surfaces 9 to 10) | at the design wavelength | 0.11 |  | 0.006 | printed | Numerical Example 5 in text.md, psi_d/psi_e |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.343; the light reaches the eye with -0.99
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- The grooves are given as the optical path in mm; their power is -2 C2, as the patent says.
- The prism A (surfaces 5 to 6) and the prism B (surfaces 7 to 8) are drawn straight.
- The light leaves with -1 diopter for rays 0.6 mm from the axis, the usual setting; examples 6 and
  7 print an eyepiece with the same convergence.
- The printed "f = -11.18" is not the focal length of the finder. The first lens alone has -11.79;
  the value is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
