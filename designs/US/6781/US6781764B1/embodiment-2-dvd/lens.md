# Objective with diffractive rings for DVD and CD, DVD, 2 mm, NA 0.48

- lens: US6781764B1/embodiment-2-dvd
- source: US6781764B1
- example: Embodiment 2 with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- numerical_aperture: 0.48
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
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at 660 nm, first
  order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 1.92.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.272 | 1.4 | 1.54044 / 55.6 | element 1, diffractive, asphere |
| 2 | -4.02 | 0.86 | air | asphere |
| 3 | infinity | 0.6 | 1.57961 | cover layer of the disc |
| 4 | infinity | 0.0037614 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.5 | -1.4945E-02 | -4.815E-03 | -2.474E-03 | 1.065E-03 | -1.053E-03 |
| 2 | 0 | 8.026E-02 | -4.24E-02 | 7.23E-03 | 0 | 0 |

Diffractive terms, in mm of light path at 0.66 µm:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | 0.00428472 | -0.007392 | -0.0021252 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.008 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed numerical aperture with the DVD is 0.6. It needs the outer zone too; the inner zone
  of the table gives 0.48.
- Surface 1 has two zones. The table here has the inner one, up to 0.96 mm from the axis. The outer
  one has the radius 1.3, K -0.5, A4 -0.011157, A6 0.002061, A8 -0.00348, A10 0.00271, A12
  -0.001466, P2 -0.1103, P4 -2.21, P6 -0.31 (P are the terms of the path of the rings in waves).
- The patent prints only nd 1.5436 and the Abbe number 55.7. The indices at the laser wavelengths,
  1.54044 at 660 nm and 1.53677 at 780 nm, are those of the same plastic in other patents of this
  company.
- The table has only the inner zone, so the aperture here is that of the inner zone.
- The phase term P4 of surface 1 is garbled in the patent text (-1.120E-2.210 for the two zones). It
  is read as -1.120E+01 (inner zone) and -2.210 (outer zone); the wave error then is 0.001 waves or
  less with both discs.
- The index of the cover layer is not printed. Here it is that of polycarbonate, 1.57961, as printed
  in other patents of this company.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.000 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
