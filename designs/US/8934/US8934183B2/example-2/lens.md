# Cemented lens with a thin resin layer against color errors, 27.7 mm

- lens: US8934183B2/example-2
- source: US8934183B2
- example: Numerical Example 2, Table 2, in text.md
- type: doublet
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.7
- f_number: 2.89
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

Two glass lenses by Canon with a layer of resin or special material between them. The layer bends
blue light differently from glass, which removes the last color error of telephoto lenses and zooms.
This is one part of a lens, not a complete lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.517 | 2.8 | 1.48749 / 70.3 | element 1, asphere |
| 2 | -16.44 | 0.4 | 1.69590 / 17.7 | element 2 |
| 3 | -13.343 | 1 | 1.84666 / 23.9 | element 3 |
| 4 | -31.496 | 25.67 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.95987E-06 | 4.45676E-07 | -1.74928E-09 | 1.82996E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.7 | mm | 0.111 | printed | lens table of Numerical Example 2, Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number is the focal length divided by the printed beam diameter at surface 1. The last
  thickness is the paraxial image distance for an object at infinity; the patent prints none.
- The table was read by an AI from the text of the patent and traced before it was taken.
