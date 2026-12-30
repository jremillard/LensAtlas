# Objective for a blue-laser optical disc, two elements, f 1.58 mm, NA 0.95

- lens: US6665130B2/example-7
- source: US6665130B2
- example: Example 7 in text.md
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
its numerical aperture of 0.85. By Konica. Two elements: a plastic front lens and a glass lens with
a thin plastic layer that carries the aspheric face and fine grooves against color errors. The disc
is covered by a layer of only 0.05 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.405 um, first order. At another wavelength λ the path is φ λ / 0.405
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
| 1 | 1.958 | 2.45 | 1.49892 / 70.4 | element 1, asphere |
| 2 | 4.843 | 0.4 | air | asphere |
| 3 | 0.9 | 0.05 | 1.50686 / 57 | plastic layer on element 2, asphere, diffractive |
| 4 | 0.95 | 1.1 | 1.71794 / 55.5 | element 2 |
| 5 | infinity | 0.1 | air |  |
| 6 | infinity | 0.05 | 1.61949 / 30 | protective layer of the disc |
| 7 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.13332 | -3.587E-03 | -1.9357E-03 | 7.7696E-05 | -1.309E-04 | -5.8564E-05 | 1.2574E-05 | -1.5381E-05 |
| 2 | 5.83 | 9.7869E-03 | -5.9931E-03 | -2.3992E-02 | -7.2116E-03 | 1.4314E-02 | 0 | 0 |
| 3 | -0.91309 | 1.0566E-01 | 2.1509E-01 | -4.8443E-01 | 2.4429E-01 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 3 | -4.5E-02 | -1.645E-02 | 2.0069E-03 | -2.538E-02 | 2.9825E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.58 | mm | 0.0051 | printed | Table 1 in text.md |
| image | paraxial image distance from the last surface |  | 0 | mm | 0.004 | printed | Table 8 in text.md: the picture lies on the rear face of the protective layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with real rays up to the numerical aperture of 0.95: they cross the axis within 0.1 um of
  the rear face of the protective layer. This proves the table.
- The patent designs the grooves for the first order. `f` and `image` follow only with the grooves;
  programs that leave them out find other values.
- The entrance pupil diameter is the printed D_IN, the width of the beam on surface 1 (2 NA f = 3.00
  mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
