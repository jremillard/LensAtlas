# Objective with diffractive rings for DVD and CD, CD, 2.765 mm, NA 0.45

- lens: US6473387B1/embodiment-1-cd
- source: US6473387B1
- example: Embodiment 1 with the CD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.765
- magnification: -0.203
- numerical_aperture: 0.45
- wavelength_um: 0.785
- reading: AI

## Description

A plastic lens by Asahi (Pentax) that reads DVD and CD. Rings on the front face work as a weak
diffractive lens; they correct the spherical aberration that comes from the different thickness of
the cover layers. Here with the CD: cover layer 1.2 mm, light of 785 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 785 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at 785 nm, first order. A
  negative C2 focuses.

## System

- Object at a distance of 15.363 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.09135.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.847 | 2.17 | 1.53665 | element 1, diffractive, asphere |
| 2 | -3.609 | 1.398 | air | asphere |
| 3 | infinity | 1.2 | 1.57326 | cover layer of the disc |
| 4 | infinity | -0.0002073 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.56 | -9.304E-03 | 2.816E-04 | 3.054E-05 | -3.441E-05 | -6.281E-06 |
| 2 | 0 | 2.865E-02 | 1.932E-04 | -2.424E-03 | 6.067E-04 | -5.228E-05 |

Diffractive terms, in mm of light path at 0.785 µm:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | 0.003925 | -0.002266295 | 5.8875e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.765 | mm | 0.0111 | printed | table in text.md |
| magnification | magnification |  | -0.203 | 1 | 0.000812 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two misprints corrected: on surface 2 A4 is 2.865E-2 and A6 is 1.932E-4; the patent text has
  2.865E-3 and 1.932E-2. As printed the wave error is more than 100 waves. With these two powers of
  ten it is below 0.005 waves with both discs, and no other choice of signs and powers of ten comes
  near.
- The focal length is printed as 2.739 and 2.765 mm (DVD and CD), but the table gives 2.7 percent
  less, as in the other embodiments of the patent. The printed magnification and working distance
  both follow from the table, so the printed focal length seems to be calculated in another way. It
  is doubtful.
- The index of the cover layer is not printed. Here it is that of polycarbonate, 1.57326, as
  printed in other patents of this company.
- Aperture: the numerical aperture at the object is the printed one at the disc, 0.45, times the
  magnification.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.001 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
