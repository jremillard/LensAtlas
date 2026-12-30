# Objective for a blue-laser optical disc, two elements, f 1.58 mm, NA 0.95

- lens: US6665130B2/example-5
- source: US6665130B2
- example: Example 5 in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.58
- magnification: -0.04
- numerical_aperture: 0.95
- wavelength_um: 0.405
- reading: AI

## Description

A tiny objective that focuses a blue laser on an optical disc, sharper than the Blu-ray lens with
its numerical aperture of 0.85. By Konica. Two elements: both of light plastic, with fine grooves on
the front face against color errors; the light source stands close, so no collimating lens is
needed. The disc is covered by a layer of only 0.05 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² in mm at the design wavelength of 0.405
  um, third order. At another wavelength λ the path is φ λ / 0.405 (λ in um). A negative C2 focuses.

## System

- Object at a distance of 37.9 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 3.37.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.672 | 2.1 | 1.52469 / 56.5 | element 1, asphere, diffractive |
| 2 | 9.466 | 0.1 | air | asphere |
| 3 | 0.821 | 1 | 1.52469 / 56.5 | element 2, asphere |
| 4 | infinity | 0.12 | air |  |
| 5 | infinity | 0.05 | 1.61949 / 30 | protective layer of the disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.21864 | -8.9968E-03 | 5.8496E-03 | -3.8981E-03 | 7.4165E-04 | 7.8469E-05 | -6.8788E-05 | -6.6828E-05 | 5.4506E-05 | -1.44E-05 |
| 2 | -127.02 | 3.6095E-02 | 3.813E-02 | -5.8021E-03 | -5.5711E-02 | 2.4405E-02 | 0 | 0 | 0 | 0 |
| 3 | -0.71812 | 2.2715E-01 | -3.425E-01 | 1.3979E+00 | -1.2187E+00 | 0 | 0 | 0 | 0 | 0 |

| surface | C2 |
|---|---|
| 1 | -2.364E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.58 | mm | 0.0051 | printed | Table 1 in text.md |
| image | paraxial image distance from the last surface |  | 0 | mm | 0.004 | printed | Table 6 in text.md: the picture lies on the rear face of the protective layer |
| magnification | size of the image divided by the size of the object |  | -0.04 |  | 0.0051 | printed | Table 1 in text.md, printed without its sign |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with real rays up to the numerical aperture of 0.95: they cross the axis within 0.9 um of
  the rear face of the protective layer. This proves the table.
- The patent designs the grooves for the third order: n = 3 in its formula n (b2 h² + b4 h⁴ + ...).
  The coefficients here are the printed ones times 3. `f` and `image` and `magnification` follow
  only with the grooves; programs that leave them out find other values.
- The entrance pupil diameter is the printed D_IN, the width of the beam on surface 1 (2 NA f = 3.00
  mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
