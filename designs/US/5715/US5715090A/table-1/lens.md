# Reversed Galilean viewfinder with two diffractive surfaces, 2 elements

- lens: US5715090A/table-1
- source: US5715090A
- example: Table 1 in text.md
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
plastic (PMMA). Rings on the two inner faces take away color fringes. The eye sits about 20 mm
behind the second lens.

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
| 1 | -87.368 | 3 | 1.493777 | element 1 |
| 2 | 141.197 | 30 | air | diffractive |
| 3 | 597.538 | 3.4 | 1.493777 | element 2, diffractive |
| 4 | -80.371 | 0 | air |  |

Materials are the refractive index. The patent prints no Abbe numbers.


Diffractive surfaces:

| surface | C2 | C4 | C6 | C8 | C10 | C12 |
|---|---|---|---|---|---|---|
| 2 | 3.388800e-04 | -9.356500e-07 | 6.466400e-09 | -2.099200e-11 | 3.375000e-14 | -2.179900e-17 |
| 3 | -2.421600e-04 | 3.801800e-07 | -4.594100e-09 | 2.032900e-11 | -2.414700e-14 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| vergence | light behind the finder | object at infinity | 0 | dioptre | 0.05 | printed | Table 1, text.md; not printed as a number, a viewfinder sends nearly parallel light to the eye |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no magnification. The table gives 0.75 at 546 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
