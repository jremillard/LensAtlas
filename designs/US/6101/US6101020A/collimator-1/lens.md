# Laser collimator of one element with a zone plate, 10 mm, embodiment 1

- lens: US6101020A/collimator-1
- source: US6101020A
- example: Embodiment 1, table 1 in text.md
- type: laser collimator
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: refractive index
- configurations: 1
- object: finite
- focal_length_mm: 10
- wavelength_um: 0.78
- reading: AI

## Description

A single lens by Fuji that makes the light of a small laser parallel for a laser printer. The laser
jumps a little in color when its temperature changes, and a plain lens would then lose its focus.
Fine rings on the back face, a zone plate, cancel this change.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: the table C2 gives the added path difference C2 r² in mm, with r in mm. A
  negative C2 focuses.
- Refractive index is at 780 nm.

## System

- Object at a distance of 9.101 from surface 1.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given in the text.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image plane: none, the light leaves parallel. The last thickness is only for drawings.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.25 | 1.51118 | cover glass of the laser |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 180.38 | 1.2 | 1.58722 |  |
| 4 | even asphere | -6.247 |  |  | diffractive, asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.0017176 | 3.171904E-04 | 6.3844654E-06 | 1.0341085E-07 | 2.8596807E-09 |

Diffractive surface:

| surface | C2 |
|---|---|
| 4 | -1.491582298E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.01 | printed | F_1 in table 2 |
| f_refraction | focal length without the zone plate |  | 10.31 | mm | 0.01 | printed | f_1 in table 2 |
| f_zone_plate | focal length of the zone plate alone |  | 335.21 | mm | 0.1 | printed | f_D in table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the zone plate by its phase coefficient B = -12.0152, in radians for each mm². C2
  = B λ / 2π. This gives the printed focal length f_D to all digits. The steps of the rings are left
  out.
- The patent prints K as an "eccentricity" that is 1 for a sphere; the usual conic constant is K -
  1. With it all rays from the laser up to 19 degrees leave parallel within 0.03 thousandths of a
  radian; with K itself they would not.
- The indices at 760, 780 and 800 nm are 1.51161, 1.51118 and 1.51077 for the cover glass and
  1.58771, 1.58722 and 1.58676 for the lens.
- The patent gives no table for the scanning lens of this embodiment, only its focal length of 210
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
