# Viewfinder eyepiece with diffractive grooves, 17.5 mm

- lens: US6144502A/example-8
- source: US6144502A
- example: Numerical Example 8 in text.md
- type: eyepiece
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 12.9
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a video camera viewfinder by Canon: the eye looks through one plastic lens at the
picture that the camera lens forms on surface 1. Fine diffractive grooves correct the colors. The
focal length is 17.5 mm, with a half field of 12.9 degrees and an exit pupil 7 mm wide at the eye.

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

- Object at a distance of 0 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 7 mm for drawings.
- Half field: 12.9 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.523 / 58.6 | plate or prism, drawn straight |
| 2 | infinity | 15.63 | air |  |
| 3 | 15.281 | 3.5 | 1.49171 / 57.4 | element 1, asphere |
| 4 | -20.808 | 1.11 | air |  |
| 5 | infinity | 0.7 | 1.523 / 58.6 | plate or prism, drawn straight, diffractive |
| 6 | infinity | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 3 | -4.4 | -5E-08 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 5 | -0.00180317 | -5.32565e-06 | -1.29262e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.5 | mm | 0.02 | printed | Numerical Example 8 in text.md |
| power_ratio | power of the grooves divided by the power of the eyepiece | at the design wavelength | 0.063 |  | 0.001 | printed | Numerical Example 8 in text.md, psi_d/psi_e |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the primary image plane, which is surface 1 (R1 = Primary IP). The light from it reaches
  the eye with -1.38 diopters.
- The grooves are given as the optical path in mm; their power is -2 C2, as the patent says.
- The exit pupil has a diameter of 7 mm, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
