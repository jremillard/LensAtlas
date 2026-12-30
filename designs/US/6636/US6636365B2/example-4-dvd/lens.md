# Objective with diffractive rings for DVD and CD, DVD, 3.22 mm, NA 0.503

- lens: US6636365B2/example-4-dvd
- source: US6636365B2
- example: Example 4 with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.22
- numerical_aperture: 0.503
- wavelength_um: 0.66
- reading: AI

## Description

A plastic lens by Konica that reads DVD and CD. Rings on the front face correct the spherical
aberration that comes from the different thickness of the cover layers. Here with the DVD: cover
layer 0.6 mm, light of 660 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 660 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm at 660
  nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.24.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.96569 | 1.94 | 1.52897 | objective, diffractive, asphere |
| 2 | -8.40241 | 1.7401 | air | asphere |
| 3 | infinity | 0.6 | 1.57721 | cover layer of the disc |
| 4 | infinity | 2.28e-05 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.7051 | 1.8305E-02 | -2.3146E-03 | 2.5402E-03 | -2.3158E-03 | 1.0966E-03 | -2.6244E-04 | 2.5284E-05 |
| 2 | 6.5698 | 2.2484E-02 | -1.1494E-02 | 5.1114E-03 | -1.3723E-03 | 2.2696E-04 | -2.7661E-05 | 1.8819E-06 |

Diffractive terms, in mm of light path at 0.66 µm:

| surface | C4 | C6 | C8 | C10 |
|---|---|---|---|---|
| 1 | -0.001541742 | 0.0001006867 | -0.000101035 | 1.248042E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22 | mm | 0.0129 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table has the inner one, for DVD and CD, up to 1.62 mm from the axis.
  The outer one, only for the DVD: radius 1.86991, K -0.3863, A4 -0.0036881, A6 -0.0076396, A8
  0.002741, A10 1.3137e-05, A12 -0.00032928, A14 8.8661e-05, A16 -7.7648e-06; light path of the
  rings in mm at 660 nm: C2 -0.0028433, C4 -0.0002207, C6 0.00029686, C8 -0.00024044, C10
  3.4921e-05.
- The same lens is example 5 of US6710939B2, with one more zone; that text repeats the coefficients
  of surface 2 of its example 3, so it is not a file of its own.
- The rings are made for 720 nm; the table has their light path at 660 nm, first order.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.003 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
