# Binocular telescope with two glass prisms, 7.7 times

- lens: US5978144A/table-1
- source: US5978144A
- example: Table I (prior art), in text.md
- type: telescope
- elements: 5
- surfaces: sphere
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope, one half of a pair of binoculars, with two glass prisms: the state of the art to
which the patent compares its one-piece plastic prism. The prisms are listed as plane blocks, so
the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14, the pupil of the eye, diameter 2.6.
- Half field: 3.5 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.291 | 4.4 | 1.5163 / 64.1 | element 1 |
| 2 | -35.123 | 2.1 | 1.6199 / 36.3 | element 2 |
| 3 | -153.46 | 28.833 | air |  |
| 4 | infinity | 8 | air |  |
| 5 | infinity | 19.99 | 1.5163 / 64.1 | erecting prism, unfolded |
| 6 | infinity | 0.5 | air |  |
| 7 | infinity | 35.72 | 1.5163 / 64.1 | erecting prism, unfolded |
| 8 | infinity | 9.296 | air |  |
| 9 | 123.59 | 1.3 | 1.80608 / 25.4 | element 3 |
| 10 | 10.304 | 6.1 | 1.5891 / 61.2 | element 4 |
| 11 | -14.356 | 0.45 | air |  |
| 12 | 13.614 | 3.9 | 1.6568 / 51.1 | element 5 |
| 13 | -35.617 | 11.3 | air |  |
| 14 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 7.7 |  | 0.05 | printed | text, data of the example |
| f_objective | focal length of the objective, surfaces 1 to 3 |  | 82.0 | mm | 0.4 | printed | Table I in text.md |
| f_eyepiece | focal length of the eyepiece, surfaces 9 to 13 |  | 10.6 | mm | 0.05 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the thickness d12 is printed as 0.5 and taken as 3.9. The printed overall
  length of 131.889 mm asks for exactly this value; with it the focal length of the eyepiece is
  10.59 mm (printed 10.6; with 0.5 mm it is 10.26) and the magnification 7.73 (printed 7.7).
- The index and Abbe number of surface 7, the second prism, are printed under the name n_5.
- The head of the table prints 82.7 mm, 10.2 mm, 7.9 times and 131.6163 mm, which belong to the
  other tables; the line above the lens data prints 82.0 mm, 10.6 mm, 7.7 times and 131.889 mm.
- The light leaves with about -2 dioptres, so the eyepiece stands slightly too near for a relaxed
  eye.
- The patent prints an "apparent" field of view 2w of 7 degrees. That is the field in front of the
  telescope.
- The table was read by an AI from the text of the patent and traced before it was taken.
