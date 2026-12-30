# Hybrid plastic lens that keeps its focus with temperature, 50 mm, f/4

- lens: US5260828A/fig-15
- source: US5260828A
- example: Lens 200 of FIG. 15, in text.md
- type: objective
- elements: 1
- surfaces: even asphere, sphere, diffractive
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 4
- wavelength_um: 0.632
- reading: AI

## Description

A lens of one plastic element with diffractive grooves on its back, by Polaroid. The plastic part
alone spreads the light; the grooves do the focusing. With changing temperature the two balance each
other.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 632 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 12.5.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.431113 | 5 | 1.4886 | acrylic, asphere |
| 2 | 232.19888 | 52.372 | air | diffractive |

Materials are given by their refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.9491434E-06 | 2.7304523E-09 |

Diffractive terms, in mm of light path at 0.632 µm:

| surface | C2 | C4 |
|---|---|---|
| 2 | -0.0173692 | 1.0042E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | Lens 200 of FIG. 15, in text.md |
| bf | paraxial image behind the last surface |  | 52.372 | mm | 0.209 | printed | table for 20 °C, text.md: BFL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the radii of 21 of the 1072 grooves. Neighboring grooves differ by one
  wavelength of path. C2 and C4 were fitted to them; they repeat all printed radii to 0.001 mm.
- The curvature of the front is printed without a sign. The text calls it negative, and only then do
  the focal length and the back focus follow.
- The index of the plastic is not printed for this wavelength. 1.4886 gives the printed focal length
  and back focus.
- Ray trace: with the full aperture the path difference is 0.004 wavelengths. So the signs and the
  fitted terms are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
