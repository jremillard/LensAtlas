# Ball lens of a gigapixel camera, 111.9 mm

- lens: US9432591B2/objective
- source: US9432591B2
- example: Table 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A ball lens of two glasses by Duke University. All faces have the same center, so the picture is
equally good in all directions, on a sphere. Many small cameras behind it each take one part of that
picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.8 | 35.568 | 1.620040 / 36.366491 | element 1 |
| 2 | 29.232 | 29.232 | 1.516800 / 64.167336 | element 2 |
| 3 | infinity | 29.232 | 1.516800 / 64.167336 | center plane, stop, element 3 |
| 4 | -29.232 | 35.568 | 1.620040 / 36.366491 | element 4 |
| 5 | -64.8 | 47.099 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| im | paraxial image distance from the last surface |  | 47.099 | mm | 0.188 | printed | last thickness of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no F-number for this lens. The focal length of the table is
  111.88 mm.
- The image is a sphere around the center of the ball, with a radius of -111.9 mm. The image plane
  of the file is right near the axis only.
- The table was read by an AI from the text of the patent and traced before it was taken.
