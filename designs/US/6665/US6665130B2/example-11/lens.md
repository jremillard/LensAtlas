# Objective for a blue-laser optical disc, two elements, f 1.39 mm, NA 0.92

- lens: US6665130B2/example-11
- source: US6665130B2
- example: Example 11 in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.39
- numerical_aperture: 0.92
- wavelength_um: 0.405
- reading: AI

## Description

A tiny objective that focuses a blue laser on an optical disc, sharper than the Blu-ray lens with
its numerical aperture of 0.85. By Konica. Two elements: both lenses of light plastic, with fine
grooves on the second face against color errors. The disc is covered by a layer of only 0.015 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.405 um, second order. At another wavelength λ the path is φ λ /
  0.405 (λ in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2.5.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.729 | 1.39 | 1.52469 / 56.5 | element 1, asphere |
| 2 | 6.774 | 0.05 | air | diffractive |
| 3 | 0.916 | 1.4 | 1.52469 / 56.5 | element 2, asphere |
| 4 | infinity | 0.055 | air |  |
| 5 | infinity | 0.015 | 1.6195 / 30 | protective layer of the disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.12084 | 1.3912E-04 | -7.7595E-03 | 1.1029E-03 | 1.3394E-03 | -4.5279E-03 | 3.856E-03 | -1.1464E-03 |
| 3 | -0.77231 | 1.2796E-01 | 5.1024E-02 | 1.0527E-01 | 6.9455E-02 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -4.6588E-02 | 2.0706E-02 | -3.345E-02 | 3.2122E-02 | -1.36826E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.39 | mm | 0.0051 | printed | Table 1 in text.md |
| image | paraxial image distance from the last surface |  | 0 | mm | 0.004 | printed | Table 12 in text.md: the picture lies on the rear face of the protective layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with real rays up to the numerical aperture of 0.92: they cross the axis within 0.3 um of
  the rear face of the protective layer. This proves the table.
- The patent designs the grooves for the second order: n = 2 in its formula n (b2 h² + b4 h⁴ + ...).
  The coefficients here are the printed ones times 2. `f` and `image` follow only with the grooves;
  programs that leave them out find other values.
- The entrance pupil diameter is the printed D_IN, the width of the beam on surface 1 (2 NA f = 2.56
  mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
