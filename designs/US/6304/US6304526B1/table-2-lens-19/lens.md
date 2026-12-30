# DVD objective, 1 element, 3 mm, NA 0.6

- lens: US6304526B1/table-2-lens-19
- source: US6304526B1
- example: Table 2 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- numerical_aperture: 0.6
- wavelength_um: 0.66
- reading: AI

## Description

A single molded glass lens by Matsushita for DVDs (object lens 19), from the patent "Optical pickup
head device". The patent turns lens, collimator and laser so that their small faults cancel each
other. The collimator before it has a focal length of 9 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 660 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.6.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2 | 1.768 | 1.60277 | element 1, asphere |
| 2 | -7.08716 | 1.7087 | air | asphere |
| 3 | infinity | 0.6 | 1.56 | cover layer of the disc |
| 4 | infinity | 0 | air | recorded layer |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.279152 | -1.16538E-03 | -6.2392E-04 | -8.8668E-05 | -2.2097E-05 |
| 2 | -42.7508 | 8.88185E-03 | -4.46658E-03 | 9.5272E-04 | -8.22884E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A6 of the second surface is -4.46658E-3, the patent text has 4.46658E-3. A
  minus sign is lost: object lens 3a of Table 1 has it, and with the minus sign the rays meet more
  than a hundred times better.
- The patent does not print the distance to the disc. It is the paraxial focus here.
- The table was read by an AI from the text of the patent and traced before it was taken.
