# Cemented lens with a thin resin layer against color errors, 359.6 mm

- lens: US8934183B2/example-3
- source: US8934183B2
- example: Numerical Example 3, Table 3, in text.md
- type: doublet
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 359.6
- f_number: 5.3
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

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.465 | 10.7 | 1.60311 / 60.7 | element 1 |
| 2 | -245.809 | 1.55 | 1.80611 / 14.9 | element 2 |
| 3 | -160.637 | 3.4 | 1.84666 / 23.9 | element 3 |
| 4 | 301.986 | 338.77 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 359.6 | mm | 1.44 | printed | lens table of Numerical Example 3, Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number is the focal length divided by the printed beam diameter at surface 1. The last
  thickness is the paraxial image distance for an object at infinity; the patent prints none.
- The table was read by an AI from the text of the patent and traced before it was taken.
