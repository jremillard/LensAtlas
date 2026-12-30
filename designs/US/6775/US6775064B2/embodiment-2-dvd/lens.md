# Objective with diffractive rings for DVD and CD, DVD, 2.34 mm, NA 0.53

- lens: US6775064B2/embodiment-2-dvd
- source: US6775064B2
- example: Embodiment 2 with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.34
- numerical_aperture: 0.53
- wavelength_um: 0.66
- reading: AI

## Description

A plastic lens by Asahi (Pentax) that reads DVD and CD. Rings on the front face work as a weak
diffractive lens; they correct the spherical aberration that comes from the different thickness of
the cover layers. Here with the DVD: cover layer 0.6 mm, light of 660 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 660 nm, as printed. The Abbe number is the one of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at 660 nm, first
  order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.5.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.508 | 1.4 | 1.54044 / 55.6 | element 1, diffractive, asphere |
| 2 | -5.288 | 1.198 | air | asphere |
| 3 | infinity | 0.6 | 1.57961 | cover layer of the disc |
| 4 | infinity | 0.0002044 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.52 | -8.303E-03 | -9.773E-04 | 3.594E-04 | -6.689E-04 | 1.343E-04 |
| 2 | 0 | 4.263E-02 | -9.634E-03 | -3.484E-03 | 3.499E-03 | -7.106E-04 |

Diffractive terms, in mm of light path at 0.66 µm:

| surface | C4 | C6 | C8 |
|---|---|---|---|
| 1 | -0.00500082 | -0.000487278 | -9.009E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.34 | mm | 0.00936 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed numerical aperture with the DVD is 0.6. It needs the outer zone too; the inner zone
  of the table gives 0.53.
- Surface 1 has two zones. The table here has the inner one, up to 1.25 mm from the axis. The outer
  one has the radius 1.533, K -0.52, A4 -0.004303, A6 -0.001395, A8 0.001717, A10 -0.001236, A12
  0.0002541, P2 -4.42763, P4 -4.87, P6 -0.602 (P are the terms of the path of the rings in waves).
- Misprints corrected: the radius of surface 1 is 1.508, the patent text has 1.580 (two digits
  exchanged; 1.508 gives the printed focal length of 2.340 mm), and A12 of surface 1 is
  +1.34300E-04, the text has a minus sign. As printed the wave error is 0.6 waves, with both changes
  below 0.01 waves with both discs.
- The patent does not print the distance from the lens to the disc. It is calculated here, so that
  the paraxial focus lies on the back of the cover layer (0.6 mm for the DVD, 1.2 mm for the CD).
- The index of the cover layer is not printed. Here it is that of polycarbonate, 1.57961, as printed
  in other patents of this company.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.006 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
