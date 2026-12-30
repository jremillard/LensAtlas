# Objective for blue-laser discs with a thin element against coma, NA 0.7, example 2

- lens: US6898024B2/example-2
- source: US6898024B2
- example: Example 2, in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- wavelength_um: 0.405
- reading: AI

## Description

The optics of a disc drive by Pentax and Hitachi for a violet laser. A nearly flat plate with weak
aspheric faces stands in front of the objective. When it is tilted it adds coma and so cancels the
error of a tilted disc. Here its two faces differ a little, so that it adds no spherical aberration.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm. The patent prints no Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 3.5.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.5066 | coma compensating element, asphere |
| 2 | infinity | 1.75 | air | asphere |
| 3 | 1.489 | 2 | 1.5066 | objective lens, asphere |
| 4 | -4.645 | 1.19 | air | asphere |
| 5 | infinity | 0.3 | 1.6223 | cover layer of the disc |
| 6 | infinity | 0 | air |  |

Materials are index at 405 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1E-03 | 0 | 0 | 0 | 0 |
| 2 | 0 | -9.99E-04 | 9.7E-07 | 0 | 0 | 0 |
| 3 | -0.65 | 1.46E-03 | -5.38E-04 | -2E-04 | -3.36E-05 | -5.5E-06 |
| 4 | 0 | 2.09E-02 | -4.89E-03 | 9.68E-04 | -1.28E-04 | 8.13E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.01 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: 2 x focal length x printed numerical aperture (0.7).
- The patent marks no stop. The first surface is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
