# Camera lens, 5 elements, 26 mm, f/1.9

- lens: US4093348A/example-1
- source: US4093348A
- example: Example 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 1.9
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta from the patent "Lens system with frontal aperture stop". It has 5 elements
with spherical surfaces only. The focal length is 26 mm at f/1.9, with a half field of 22.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.9 | 4.3 | 1.691 / 54.75 | element 1 |
| 2 | 174.773 | 3.7 | air |  |
| 3 | -17.325 | 0.9 | 1.683 / 31.52 | element 2 |
| 4 | 18.827 | 1.5 | air |  |
| 5 | -24.507 | 1 | 1.64769 / 33.88 | element 3 |
| 6 | 156.406 | 2.9 | 1.7725 / 49.63 | element 4 |
| 7 | -12.985 | 0.15 | air |  |
| 8 | 21.466 | 3.4 | 1.7725 / 49.63 | element 5 |
| 9 | 71.587 | 18.50357 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies in front of the lens. The patent prints no distance for it.
- Table 1 has lost the minus sign of surface 5 and the radius of surface 6. Claim 10 prints both:
  -24.507 and 156.406.
- The table was read by an AI from the text of the patent and traced before it was taken.
