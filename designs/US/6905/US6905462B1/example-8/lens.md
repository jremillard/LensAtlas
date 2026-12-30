# Endoscope objective, 4 elements, 1.063 mm

- lens: US6905462B1/example-8
- source: US6905462B1
- example: Example 8 (Table 8) in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.063
- half_field_deg: 65.5
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Corporation from the patent "Endoscope image pickup optical
system". It has 4 elements with spherical surfaces only. The focal length is 1.063 mm, with a half
field of 65.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 65.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4483 | 1.883 / 40.78 | element 1 |
| 2 | 0.7634 | 0.934 | air |  |
| 3 | 7.0411 | 1.4944 | 1.713 / 53.84 | element 2 |
| 4 | -1.5841 | 0.0872 | air |  |
| 5 | infinity | 0.3645 | air | stop |
| 6 | infinity | 0.7721 | 1.514 / 75 |  |
| 7 | infinity | 0.1245 | air |  |
| 8 | 3.0374 | 1.0336 | 1.6968 / 55.53 | element 3 |
| 9 | -1.3163 | 0.3238 | 1.84666 / 23.78 | element 4 |
| 10 | -6.8892 | 0.9373 | air |  |
| 11 | infinity | 0.6227 | 1.51633 / 64.15 |  |
| 12 | infinity | 0.934 | 1.53172 / 48.91 |  |
| 13 | infinity | -0.02716341 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.063 | mm | 0.00425 | printed | Example 8 (Table 8) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 5 is a flat row in air behind the second lens. It is taken for the aperture stop; the text
  does not say so.
- The table was read by an AI from the text of the patent and traced before it was taken.
