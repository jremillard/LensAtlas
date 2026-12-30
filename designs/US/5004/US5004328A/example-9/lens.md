# Ball lens, 3 elements, 10 mm, f/1

- lens: US5004328A/example-9
- source: US5004328A
- example: Example 9 in text.md
- type: ball lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A ball lens by Canon Kabushiki Kaisha from the patent "Spherical lens and imaging device using the
same". It has 3 elements with spherical surfaces only. The focal length is 10 mm at f/1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 3.459 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 5, sphere with the radius -10.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10 | 6.541 | 2.5 / 20 | element 1 |
| 2 | 3.459 | 6.918 | 2.301 / 31.3 | element 2 |
| 3 | -3.459 | 6.541 | 2.5 / 20 | element 3 |
| 4 | -10 | 0 | air |  |
| 5 | -10 |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | Example 9 in text.md |
| bf | paraxial image distance from the last surface |  | 0 | mm | 0.05 | printed | Numerical example 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Numerical example 20 is the same lens: the image lies on the back of the lens (l = 0).
- Stop: the text puts the diaphragm on a plane through the centre of the sphere, inside element 2.
- A sphere of glass inside a shell of another glass, all surfaces with one centre. The radius of the
  sphere is set to 10.
- The lens has no axis of its own: every direction is treated alike. The image lies on a sphere
  around the same centre with the focal length as its radius, as the patent says, so the image
  surface is curved here.
- The table was read by an AI from the text of the patent and traced before it was taken.
