# Objective with diffractive rings for DVD and CD, DVD, 3.33 mm, NA 0.51

- lens: US6480344B1/embodiment-2-dvd
- source: US6480344B1
- example: Embodiment 2 with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- numerical_aperture: 0.51
- wavelength_um: 0.655
- reading: AI

## Description

A plastic lens by Asahi (Pentax) that reads DVD and CD. Rings on the front face work as a weak
diffractive lens; they correct the spherical aberration that comes from the different thickness of
the cover layers. Here with the DVD: cover layer 0.6 mm, light of 655 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 655 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at 655 nm, first
  order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.38.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.034 | 2.19 | 1.54063 | element 1, diffractive, asphere |
| 2 | -7.273 | 1.754 | air | asphere |
| 3 | infinity | 0.6 | 1.57982 | cover layer of the disc |
| 4 | infinity | -0.0001541 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.44 | -3.351E-03 | -4.403E-04 | -1.557E-04 | 3.942E-05 | -9.537E-06 |
| 2 | 0 | 1.696E-02 | -5.294E-03 | 1.529E-03 | -3.852E-04 | 4.009E-05 |

Diffractive terms, in mm of light path at 0.655 µm:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | 0.00655 | -0.000975295 | -9.4189E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed numerical aperture with the DVD is 0.6. It needs the outer zone too; the inner zone
  of the table gives 0.51.
- Surface 1 has two zones. The table here has the inner one, up to 1.69 mm from the axis. The outer
  one is made for the disc with the thin cover only: radius 2.134, K -0.441, A4 -0.00082, A6
  -0.000135, A8 -0.000134, A10 4.91e-05, A12 -1.06e-05, moved along the axis by -0.0158 mm. It has
  no rings.
- The index of the cover layer is not printed. Here it is that of polycarbonate, 1.57982, as printed
  in other patents of this company.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.007 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
