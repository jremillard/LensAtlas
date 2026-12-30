# Objective with diffractive rings for DVD and CD, CD, 3.38 mm, NA 0.47

- lens: US6839189B2/embodiment-1-cd
- source: US6839189B2
- example: The embodiment with the CD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- numerical_aperture: 0.47
- wavelength_um: 0.785
- reading: AI

## Description

A plastic lens by Konica that reads DVD and CD. Rings on the front face correct the spherical
aberration that comes from the different thickness of the cover layers. Here with the CD: cover
layer 1.2 mm, light of 785 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 785 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm at 785
  nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.178.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1323 | 2.2 | 1.53716 | objective, diffractive, asphere |
| 2 | -7.8543 | 1.399 | air | asphere |
| 3 | infinity | 1.2 | 1.57063 | cover layer of the disc |
| 4 | infinity | -0.0001337 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.2554 | 2.0526E-02 | -1.7912E-03 | 3.4811E-05 | 6.9554E-06 | 0 | 0 |
| 2 | 10.562 | 2.159E-02 | -1.0334E-02 | 5.2467E-03 | -1.7878E-03 | 3.2508E-04 | -2.2792E-05 |

Diffractive terms, in mm of light path at 0.785 µm:

| surface | C4 | C6 | C8 | C10 |
|---|---|---|---|---|
| 1 | -0.00167211 | 0.0002912769 | -0.0001733592 | 2.630889E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table has the inner one, for DVD and CD, up to 1.589 mm from the
  axis. The outer one, only for the DVD: radius 2.0461, K -0.94571, A0 -9.2e-05, A4 -0.0071766, A6
  0.0022885, A8 0.0007663, A10 -0.00029419, A12 1.7308e-05, A14 1.1369e-06; light path of the rings
  in mm at 655 nm: C2 0.0090562, C4 -0.014106, C6 0.0062345, C8 -0.0012605, C10 9.5355e-05.
- The rings are made for 655 nm; the table has their light path at 785 nm, first order.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.004 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
