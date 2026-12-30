# Objective with diffractive rings for DVD and CD, DVD, 3.33 mm, NA 0.5

- lens: US6480344B1/embodiment-1-dvd
- source: US6480344B1
- example: Embodiment 1 with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- numerical_aperture: 0.5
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
- Entrance pupil diameter 3.32.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.122 | 2.19 | 1.54063 | element 1, diffractive, asphere |
| 2 | -7.872 | 1.735 | air | asphere |
| 3 | infinity | 0.6 | 1.57982 | cover layer of the disc |
| 4 | infinity | -0.00016 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.44 | -2.539E-03 | -4.11E-04 | -1.293E-04 | 1.407E-05 | -4.54E-06 |
| 2 | 0 | 1.822E-02 | -6.77E-03 | 1.628E-03 | -2.61E-04 | 1.86E-05 |

Diffractive terms, in mm of light path at 0.655 µm:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -0.0009694 | -0.001160005 | -0.000107551 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed numerical aperture with the DVD is 0.6. It needs the outer zone too; the inner zone
  of the table gives 0.5.
- Surface 1 has two zones. The table here has the inner one, up to 1.66 mm from the axis. The outer
  one is made for the disc with the thin cover only: radius 2.115, K -0.441, A4 -0.000438, A6
  -0.000184, A8 -9.53e-05, A10 1.55e-05, A12 -5.29e-06, moved along the axis by -0.0254 mm. It has
  no rings.
- The index of the cover layer is not printed. Here it is that of polycarbonate, 1.57982, as printed
  in other patents of this company.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.005 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
