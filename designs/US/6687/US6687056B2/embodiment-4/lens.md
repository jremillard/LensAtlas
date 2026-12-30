# DVD objective, 1 element with grating, NA 0.65

- lens: US6687056B2/embodiment-4
- source: US6687056B2
- example: Table I, Embodiment 4 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.558
- numerical_aperture: 0.65
- wavelength_um: 0.66
- reading: AI

## Description

A single plastic lens by Philips for optical discs. Its front face has a grating and a few flat
steps. Together they keep the lens sharp both when it warms up and when the color of the laser
changes. The material is the plastic COC.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 660 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 660 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.3.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.62228727 | 2.194 | 1.5309 | element 1, diffractive, asphere |
| 2 | -4.48741191 | 0.973 | air | asphere |
| 3 | infinity | 0.6 | 1.5796 | cover layer of the disc |
| 4 | infinity | 0 | air | recorded layer |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 8.3940311E-03 | -9.1696124E-04 | 1.0979681E-03 | -4.1309786E-04 | 4.9071182E-05 | 0 | 0 |
| 2 | -1 | 2.852619E-02 | -4.6668186E-03 | -3.6752428E-03 | 6.3619582E-03 | -7.503492E-03 | 4.6641069E-03 | -1.0757204E-03 |

Diffractive terms, in mm of light path at 0.66 µm:

| surface | C2 | C4 |
|---|---|---|
| 1 | -0.0005252113 | -0.002533 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 0 | mm | 0.004 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the faces as z = B2 r² + B4 r⁴ and so on. B2 is turned into a radius, 1/(2 B2),
  with K = -1.
- The grating is printed as a phase A r² + G r⁴ in radians, used in order -1. It is turned into a
  light path in mm with 0.660/(2 pi) µm. With the other sign the rays do not meet.
- The front face also has steps, rings that are whole numbers of wavelengths high (height unit
  1.2432 µm). At 660 nm they change nothing, so they are left out here. When the temperature or the
  wavelength changes, they correct the lens.
- The recorded layer is behind the printed distance to the disc and the 0.6 mm cover; the paraxial
  focus falls within 0.0022 mm of it. The focal length is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
