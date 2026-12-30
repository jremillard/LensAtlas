# Ball lens, 3 elements, 19.02 mm, f/2.8

- lens: US5004328A/example-4
- source: US5004328A
- example: Example 4 in text.md
- type: ball lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.02
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A ball lens by Canon Kabushiki Kaisha from the patent "Spherical lens and imaging device using the
same". It has 3 elements with spherical surfaces only. The focal length is 19.02 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 2. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10 | 4.6 | 1.80518 / 25.4 | element 1 |
| 2 | 5.4 | 10.8 | 1.53172 / 48.9 | element 2 |
| 3 | -5.4 | 4.6 | 1.80518 / 25.4 | element 3 |
| 4 | -10 | 9.019255 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.02 | mm | 0.0761 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A sphere of glass inside a shell of another glass, all surfaces with one centre. The radius of the
  sphere is set to 10.
- The lens has no axis of its own: every direction is treated alike and the image lies on a sphere
  around the same centre. The image plane here is flat, at the paraxial focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
