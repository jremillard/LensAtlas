# Objective with diffractive rings for DVD and CD, DVD, 3.341 mm, NA 0.5

- lens: US6807018B2/example-1-dvd
- source: US6807018B2
- example: Example 1 with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.341
- numerical_aperture: 0.5
- wavelength_um: 0.657
- reading: AI

## Description

A plastic lens by Asahi (Pentax) that reads DVD and CD. Rings on the front face work as a weak
diffractive lens; they correct the spherical aberration that comes from the different thickness of
the cover layers. Here with the DVD: cover layer 0.6 mm, light of 657 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 657 nm, as printed. The Abbe number is the one of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ in mm at 657 nm, first order. A
  negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.356.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.107 | 2.21 | 1.54056 / 55.6 | element 1, diffractive, asphere |
| 2 | -7.8745 | 1.727 | air | asphere |
| 3 | infinity | 0.6 | 1.57982 | cover layer of the disc |
| 4 | infinity | 0.0001945 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.5 | -2.35E-03 | -1.881E-04 | -9.743E-05 | 2.988E-05 | -6.503E-06 |
| 2 | 0 | 1.502E-02 | -2.825E-03 | 1.942E-04 | -7.93E-07 | -1.547E-07 |

Diffractive terms, in mm of light path at 0.657 µm:

| surface | C4 | C6 |
|---|---|---|
| 1 | -0.001166175 | -8.61327E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.341 | mm | 0.0134 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed numerical aperture with the DVD is 0.6. It needs the outer zone too; the inner zone
  of the table gives 0.5.
- Surface 1 has two zones. The table here has the inner one, up to 1.678 mm from the axis. The outer
  one has the radius 2.158, K -0.5, A4 -3.885e-05, A6 4.212e-05, A8 -8.706e-05, A10 2.376e-05, A12
  -4.646e-06, P2 -4.61421, P4 -0.06629, P6 -0.05255 (P are the terms of the path of the rings in
  waves).
- Surface 2 is a little toric on purpose: the patent prints the radii -7.876 in y and -7.873 in x.
  The difference gives an astigmatism of 0.012 waves that helps with light at an angle. The table
  has the mean, -7.8745.
- The patent does not print the distance from the lens to the disc. It is calculated here, so that
  the paraxial focus lies on the back of the cover layer (0.6 mm for the DVD, 1.2 mm for the CD).
- The index of the cover layer is not printed. Here it is that of polycarbonate, 1.57982, as printed
  in other patents of this company.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.004 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
