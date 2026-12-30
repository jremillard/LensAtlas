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
- Stop: 5.4 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 5, sphere with the radius -19.01925.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10 | 4.6 | 1.80518 / 25.4 | element 1 |
| 2 | 5.4 | 10.8 | 1.53172 / 48.9 | element 2 |
| 3 | -5.4 | 4.6 | 1.80518 / 25.4 | element 3 |
| 4 | -10 | 9.01925 | air |  |
| 5 | -19.01925 |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.02 | mm | 0.0761 | printed | Example 4 in text.md |
| bf | paraxial image distance from the last surface |  | 9.01925 | mm | 0.036 | printed | Numerical Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Numerical Example 12 is the same lens. It prints the focal length and the radius of the image as
  19.01925 mm and the distance from the lens to the image as 9.01925 mm.
- Stop: the text puts the diaphragm on a plane through the centre of the sphere, inside element 2.
- A sphere of glass inside a shell of another glass, all surfaces with one centre. The radius of the
  sphere is set to 10.
- The lens has no axis of its own: every direction is treated alike. The image lies on a sphere
  around the same centre with the focal length as its radius, as the patent says, so the image
  surface is curved here.
- The table was read by an AI from the text of the patent and traced before it was taken.
