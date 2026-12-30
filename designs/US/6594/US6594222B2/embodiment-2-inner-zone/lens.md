# Optical pickup lens, 1 element, 3.214 mm, f/0.992

- lens: US6594222B2/embodiment-2-inner-zone
- source: US6594222B2
- example: Embodiment 2 in text.md
- type: optical pickup lens
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.214
- f_number: 0.992
- wavelength_um: 0.659
- reading: AI

## Description

An optical pickup lens by Pentax Corporation from the patent "Objective lens for optical pick-up".
It has 1 element and 2 aspheric surfaces. The focal length is 3.214 mm at f/0.992.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 659 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints the optical path of the diffractive surface in wavelengths, (P2 h² + P4 h⁴ + P6
  h⁶ + …) times the wavelength. The table below has it in mm.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 659 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 3.24.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last surface stands at the paraxial
  focus, behind the cover plate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.004 | 2.08 | 1.54048 | element 1, diffractive, asphere |
| 2 | -8.307 | 1.66305 | air | asphere |
| 3 | infinity | 0.6 | 1.58 | plate |
| 4 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.48 | -2.09747E-03 | -3.842E-04 | -1.854E-04 | 3.521E-05 | -9E-06 |
| 2 | 0 | 2.0043E-02 | -7.513E-03 | 1.638E-03 | -1.981E-04 | 1.029E-05 |

Diffractive terms, in mm of light path at 0.659 µm:

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 1 | -6.037099E-05 | -0.001294737 | -0.0001445978 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.214 | mm | 0.0129 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first surface has two zones: the inner one (h below 1.62 mm) serves both kinds of disc, the
  outer one (h from 1.62 to 1.93 mm) only the DVD. FORMAT.md has no form for zones, so each zone is
  a lens of its own here; the second surface is the same for both.
- This is the inner zone. Its light has a numerical aperture of 0.50 for the CD (790 nm, focal
  length 3.236 mm, index 1.53653).
- The cover plate of the DVD is 0.6 mm thick. The patent does not print its index, 1.58 is taken.
  With it the light is sharp.
- Misprint corrected: A8 of the second surface is printed as -1.63800E-03 and taken as +1.638E-03.
  Then both zones focus sharply (0.001 mm on the axis); as printed no zone does, and light at the
  edge misses the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
