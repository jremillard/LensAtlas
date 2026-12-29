# Eyepiece, 3 elements, 48 mm

- lens: US7177087B2/example-1
- source: US7177087B2
- example: Example 1 in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Leupold &amp; Stevens, Inc. from the patent "Compound asperic ocular for riflescope".
It has 3 elements and one aspheric surface. The focal length is 48 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.661677 | 9 | 1.491756 / 57.44 | element 1, asphere |
| 2 | -41.15129 | 0.5 | air |  |
| 3 | -118.852131 | 3.5 | 1.75513 / 27.38 | element 2 |
| 4 | 41.986456 | 8.5 | 1.5725 / 57.55 | element 3 |
| 5 | -71.729138 | 38.1301 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -4.089255 | -3.3933E-07 | -3.6632E-09 | 2.801E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48 | mm | 0.192 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07177087-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent gives the glasses only by name or code: surface 1 PMMA, surface 3 N-SF4, surface 4
  BAK1. The indices and Abbe numbers of named glasses are those of the maker's catalog at the d
  line, from the glass files of ZemaxGlass, not from the patent.
