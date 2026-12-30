# Optical pickup lens, 1 element, 3.36 mm, f/0.994

- lens: US6594222B2/embodiment-1-inner-zone
- source: US6594222B2
- example: Embodiment 1 in text.md
- type: optical pickup lens
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- f_number: 0.994
- wavelength_um: 0.656
- reading: AI

## Description

An optical pickup lens by Pentax Corporation from the patent "Objective lens for optical pick-up".
It has 1 element and 2 aspheric surfaces. The focal length is 3.36 mm at f/0.994.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 656 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints the optical path of the diffractive surface in wavelengths, (P2 h² + P4 h⁴ + P6
  h⁶ + …) times the wavelength. The table below has it in mm.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 656 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 3.38.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last surface stands at the paraxial
  focus, behind the cover plate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.101 | 2.21 | 1.54059 | element 1, diffractive, asphere |
| 2 | -8.45 | 1.73976 | air | asphere |
| 3 | infinity | 0.6 | 1.58 | plate |
| 4 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.5 | -1.811E-03 | -2.449E-04 | -1.75E-05 | -3.514E-06 | -2.56E-06 |
| 2 | 0 | 1.602E-02 | -3.268E-03 | 1.299E-04 | 3.203E-05 | -3.745E-06 |

Diffractive terms, in mm of light path at 0.656 µm:

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 1 | 0 | -0.001084368 | -9.8728E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first surface has two zones: the inner one (h below 1.69 mm) serves both kinds of disc, the
  outer one (h from 1.69 to 2.02 mm) only the DVD. FORMAT.md has no form for zones, so each zone is
  a lens of its own here; the second surface is the same for both.
- This is the inner zone. Its light has a numerical aperture of 0.50 for the CD (790 nm, focal
  length 3.384 mm, index 1.53653).
- The cover plate of the DVD is 0.6 mm thick. The patent does not print its index, 1.58 is taken.
  With it the light is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
