# Objective with diffractive rings for DVD and CD, DVD, 2.343 mm, NA 0.53

- lens: US6477129B2/common-region-dvd
- source: US6477129B2
- example: Numerical example with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.343
- numerical_aperture: 0.53
- wavelength_um: 0.659
- reading: AI

## Description

A plastic lens that Hitachi uses to read DVD and CD in a thin drive with only one moving lens. Rings
on the front face work as a weak diffractive lens; they correct the spherical aberration that comes
from the different thickness of the cover layers. The lens is made so that it can be tilted a little
to balance both discs. Here with the DVD: cover layer 0.6 mm, light of 659 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 659 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ in mm at 659 nm, first order. A
  negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.5.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.498 | 1.4 | 1.54048 | element 1, diffractive, asphere |
| 2 | -5.396 | 1.190044 | air | asphere |
| 3 | infinity | 0.6 | 1.5796 | cover layer of the disc |
| 4 | infinity | -1e-07 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.5 | -1.003E-02 | -8.9E-04 | -2.096E-03 | 1.153E-03 | -4.726E-04 |
| 2 | 0 | 3.487E-02 | -4.555E-03 | -8.012E-03 | 4.148E-03 | -7.008E-04 |

Diffractive terms, in mm of light path at 0.659 µm:

| surface | C4 | C6 |
|---|---|---|
| 1 | -0.004568188 | -0.000803321 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.343 | mm | 0.00937 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two misprints corrected: A4 of surface 1 is -1.0030E-2 and A4 of surface 2 is +3.4870E-2; the
  patent text has -1.0030E-3 and -3.4870E-2. As printed the wave error is about 40 waves; with these
  two changes it is 0.03 waves or less with both discs, and no other pair of signs and powers of ten
  comes near. Lenses of the same kind (US6775064B2) also have a positive A4 on the rear face.
- Some misprint seems to be left: the table gives a focal length 0.3 percent below the printed one,
  and a small wave error stays.
- The table has the inner zone, for DVD and CD, up to 1.25 mm from the axis; the aperture here is
  that of this zone. The outer one, only for the DVD, goes on to 1.40 mm (NA 0.6): radius 1.541, K
  -0.5, A4 -0.00231, A6 6.06e-05, A8 -0.000109, A10 0.000103, A12 -0.000225; path of the rings in
  waves at 659 nm: P2 -7.6387, P4 -1.5.
- The sister patent US6487161B2 prints the same table, but A6 of surface 2 is -4.8550E-3 there and
  -4.5550E-3 here. Both are equally sharp.
- The patent does not print the distance from the lens to the disc. It is calculated here, so that
  the paraxial focus lies on the back of the cover layer.
- The index of the cover layer is not printed. 1.5796 is about that of polycarbonate.
- Check: the wave error on the axis is 0.028 waves (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
