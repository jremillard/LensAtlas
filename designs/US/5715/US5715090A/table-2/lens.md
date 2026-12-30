# Reversed Galilean viewfinder with a diffractive surface, 2 elements

- lens: US5715090A/table-2
- source: US5715090A
- example: Table 2 in text.md
- type: viewfinder
- elements: 2
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.546
- reading: AI

## Description

A simple viewfinder by Kodak: a negative lens in front and a positive lens at the eye, both of
plastic (PMMA). Rings on the back of the first lens take away color fringes. The eye sits about 20
mm behind the second lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546 nm.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ and so on, in mm, at the design
  wavelength of 546 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 5 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -83.026 | 3 | 1.493777 | element 1 |
| 2 | 147.938 | 30 | air | diffractive |
| 3 | 513.199 | 3.4 | 1.493777 | element 2 |
| 4 | -77.518 | 0 | air |  |

Materials are the refractive index. The patent prints no Abbe numbers.


Diffractive surface:

| surface | C2 | C4 | C6 | C8 | C10 | C12 |
|---|---|---|---|---|---|---|
| 2 | 1.777900e-04 | -7.065300e-07 | 4.750300e-09 | -1.508200e-11 | 2.255300e-14 | -1.289400e-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| vergence | light behind the finder | object at infinity | 0 | dioptre | 0.05 | printed | Table 2, text.md; not printed as a number, a viewfinder sends nearly parallel light to the eye |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no magnification. The table gives 0.75 at 546 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
