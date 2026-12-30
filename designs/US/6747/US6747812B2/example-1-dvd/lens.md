# Objective with diffractive rings for DVD and CD, DVD, 2.3 mm, NA 0.513

- lens: US6747812B2/example-1-dvd
- source: US6747812B2
- example: The example with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.3
- numerical_aperture: 0.513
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
- Entrance pupil diameter 2.362.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.45483 | 1.33 | 1.53956 | objective, diffractive, asphere |
| 2 | -5.7378 | 1.183 | air | asphere |
| 3 | infinity | 0.6 | 1.57718 | cover layer of the disc |
| 4 | infinity | -0.0003286 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.905 | 8.7788E-02 | -2.8206E-02 | 1.3792E-02 | -6.4865E-03 | 3.3167E-03 | -1.1835E-03 |
| 2 | -6.240217 | 3.80874E-02 | -8.73807E-03 | 1.24413E-02 | -1.94415E-02 | 1.02651E-02 | -3.62752E-03 |

Diffractive terms, in mm of light path at 0.66 µm:

| surface | C4 | C6 | C8 | C10 |
|---|---|---|---|---|
| 1 | -0.004830148 | -0.0002824609 | -8.63213E-05 | -0.0001881957 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3 | mm | 0.0092 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table has the inner one, for DVD and CD, up to 1.181 mm from the
  axis. The outer one, only for the DVD: radius 1.81448, K -1.2095, A0 0.018301, A4 0.091722, A6
  -0.026418, A8 0.0041251, A10 -0.0021477, A12 0.0016812, A14 -0.00037509; light path of the rings
  in mm at 660 nm: C2 -0.0079887, C4 0.0054259, C6 -0.0032567, C8 9.6005e-05, C10 0.00010036. Behind
  the outer zone surface 2 has the radius -6.10384, K 13.8199, A0 -0.001672, A4 0.0384844, A6
  -0.019731, A8 0.00316914, A10 0.00214569, A12 -0.00133424, A14 0.000199805.
- Misprint corrected: the four path terms of surface 1 are C4 to C10; the patent text calls them C2
  to C8. With the printed names the focal length is 2.254 mm and the wave error more than 1 wave;
  with C4 to C10 the printed focal length (2.30 mm) and a sharp focus come out.
- The patent does not print the distance from the lens to the disc. It is calculated here, so that
  the paraxial focus lies on the back of the cover layer.
- The rings are made for 690 nm; the table has their light path at 660 nm, first order.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.001 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
