# Viewfinder eyepiece with diffractive grooves, 18.67 mm

- lens: US6144502A/example-6
- source: US6144502A
- example: Numerical Example 6 in text.md
- type: eyepiece
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a video camera viewfinder by Canon: the eye looks through one plastic lens at the
picture that the camera lens forms on surface 1. Fine diffractive grooves correct the colors. The
focal length is 18.67 mm, with a half field of 12.1 degrees and an exit pupil 7 mm wide at the eye.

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
- Half field: 12.1 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.44 | air |  |
| 2 | infinity | 24 | 1.5709 / 33.8 | plate or prism, drawn straight |
| 3 | infinity | 0.45 | air |  |
| 4 | 31.645 | 2.35 | 1.49171 / 57.4 | element 1, asphere |
| 5 | -13.621 | 15 | air | diffractive |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0.10253 | -8.46894E-05 | -2.01808E-07 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 5 | -0.00143312 | -7.89081e-06 | -6.6522e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.67 | mm | 0.02 | printed | Numerical Example 6 in text.md |
| power_ratio | power of the grooves divided by the power of the eyepiece | at the design wavelength | 0.054 |  | 0.001 | printed | Numerical Example 6 in text.md, psi_d/psi_e |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the primary image plane, which is surface 1 (R1 = Primary IP). The light from it reaches
  the eye with -1.04 diopters.
- The grooves are given as the optical path in mm; their power is -2 C2, as the patent says.
- The exit pupil has a diameter of 7 mm, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
