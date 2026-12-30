# Objective with diffractive rings for DVD and CD, DVD, 2.33 mm, NA 0.47

- lens: US6636365B2/example-2-dvd
- source: US6636365B2
- example: Example 2 with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.33
- numerical_aperture: 0.47
- wavelength_um: 0.655
- reading: AI

## Description

A plastic lens by Konica that reads DVD and CD. Rings on the front face correct the spherical
aberration that comes from the different thickness of the cover layers. Here with the DVD: cover
layer 0.6 mm, light of 655 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 655 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm at 655
  nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.1902.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.45979 | 1.2 | 1.54094 | objective, diffractive, asphere |
| 2 | -6.5648 | 1.27787 | air | asphere |
| 3 | infinity | 0.6 | 1.57752 | cover layer of the disc |
| 4 | infinity | -0.0005763 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.7548 | 4.05003E-02 | 3.14654E-03 | -5.72872E-03 | 1.16004E-03 | 0 | 0 |
| 2 | 5.90481 | 4.2395E-02 | -8.29666E-03 | -2.07583E-02 | 2.23298E-02 | -9.11E-03 | 1.38455E-03 |

Diffractive terms, in mm of light path at 0.655 µm:

| surface | C4 | C6 | C8 | C10 |
|---|---|---|---|---|
| 1 | -0.00614934 | 0.001999115 | -0.002220477 | 0.0005941396 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.33 | mm | 0.00932 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table has the inner one, for DVD and CD, up to 1.0951 mm from the
  axis. The outer one, only for the DVD: radius 1.57087, K -0.237743, A4 0.0265976, A6 -0.0162599,
  A8 -0.0033313, A10 0.00117216; light path of the rings in mm at 655 nm: C2 -0.0109818, C4
  0.00860593, C6 -0.00177199, C8 -0.00335676, C10 0.00118213.
- The rings are made for 720 nm; the table has their light path at 655 nm, first order.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.001 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
