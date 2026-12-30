# Optical disc lens or collimator, 3 elements, 1.78303 mm

- lens: US6624951B2/example-6
- source: US6624951B2
- example: Example 6 in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.78303
- wavelength_um: 0.405
- reading: AI

## Description

An optical disc lens or collimator by Minolta Co., Ltd. from the patent "Objective lens system for
optical pickups". It has 3 elements and 1 aspheric surface. The focal length is 1.78303 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405000 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.031. The patent prints the
  numerical aperture, 0.85, and no F-number.
- Field: not given in the text.
- Image plane: surface 6, the rear face of the cover layer of the disc.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.239 | 1.2 | 1.79928 | element 1, asphere |
| 2 | 7.407 | 0.856 | air |  |
| 3 | 1.471 | 0.921 | 1.79928 | element 2 |
| 4 | infinity | 0.2 | air |  |
| 5 | infinity | 0.35 | 1.53022 | element 3 |
| 6 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.44071E-03 | 4.25673E-03 | -8.83951E-03 | 7.40306E-03 | -3.67869E-03 | 9.58843E-04 | -1.05207E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.783030303 | mm | 0.00713 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is not printed by itself. It follows from the printed r3/f = 0.825 and r3 =
  1.471.
- Indices are for 405 nm: 1.53022 (1.51680 at the d line), 1.79928 (1.77250 at the d line). The text
  has no Abbe numbers.
- Surfaces 5 and 6 are the cover layer of the disc. The light comes to a focus on surface 6: real
  rays over the full aperture meet the axis within 0.003 mm of it.
- The table was read by an AI from the text of the patent and traced before it was taken.
