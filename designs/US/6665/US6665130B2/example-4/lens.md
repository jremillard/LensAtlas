# Objective for a blue-laser optical disc, two elements, f 1.58 mm, NA 0.95

- lens: US6665130B2/example-4
- source: US6665130B2
- example: Example 4 in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.58
- numerical_aperture: 0.95
- wavelength_um: 0.405
- reading: AI

## Description

A tiny objective that focuses a blue laser on an optical disc, sharper than the Blu-ray lens with
its numerical aperture of 0.85. By Konica. Two elements: both of light plastic, with fine grooves on
the front face against color errors. The disc is covered by a layer of only 0.05 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.405 um, third order. At another wavelength λ the path is φ λ / 0.405
  (λ in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 3.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.673 | 2.05 | 1.52469 / 56.5 | element 1, asphere, diffractive |
| 2 | 7.746 | 0.1 | air | asphere |
| 3 | 0.818 | 1 | 1.52469 / 56.5 | element 2, asphere |
| 4 | infinity | 0.1 | air |  |
| 5 | infinity | 0.05 | 1.61949 / 30 | protective layer of the disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.24597 | -6.9696E-03 | 8.8911E-03 | -5.5545E-03 | 8.2039E-04 | 5.9345E-05 | -1.6375E-04 | -7.6407E-05 | 8.4285E-05 | -2.2669E-05 |
| 2 | 28.559 | 5.3905E-02 | -5.3196E-03 | -5.048E-02 | 7.5481E-03 | 4.4929E-03 | 0 | 0 | 0 | 0 |
| 3 | -0.64726 | 2.6566E-01 | -4.7477E-01 | 1.6866E+00 | -1.4626E+00 | 0 | 0 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -1.8E-02 | -4.8414E-04 | 2.75931E-04 | 5.4462E-05 | -2.27475E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.58 | mm | 0.0051 | printed | Table 1 in text.md |
| image | paraxial image distance from the last surface |  | 0 | mm | 0.004 | printed | Table 5 in text.md: the picture lies on the rear face of the protective layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with real rays up to the numerical aperture of 0.95: they cross the axis within 0.3 um of
  the rear face of the protective layer. This proves the table.
- The patent designs the grooves for the third order: n = 3 in its formula n (b2 h² + b4 h⁴ + ...).
  The coefficients here are the printed ones times 3. `f` and `image` follow only with the grooves;
  programs that leave them out find other values.
- The entrance pupil diameter is the printed D_IN, the width of the beam on surface 1 (2 NA f = 3.00
  mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
