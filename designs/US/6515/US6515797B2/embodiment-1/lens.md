# Eyepiece for a display, 3 elements, 15.789 mm

- lens: US6515797B2/embodiment-1
- source: US6515797B2
- example: Embodiment 1 in text.md
- type: eyepiece for a display
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.789
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a display by Canon Kabushiki Kaisha from the patent "Viewfinder apparatus and
optical apparatus having the same". It has 3 elements with spherical surfaces only. The focal length
is 15.789 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50 | 11 | 1.492 / 57 | element 1 |
| 2 | -16 | 0.5 | air |  |
| 3 | -100 | 2 | 1.492 / 57 | element 2 |
| 4 | -14 | 12 | air |  |
| 5 | 477 | 2.5 | 1.492 / 57 | element 3 |
| 6 | -16.8 | 4.62382 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fr | focal length of the first two lenses | surfaces 1 to 4 | 18.41 | mm | 0.012 | printed | embodiment 1, f_r |
| ftheta | focal length of the last lens | surfaces 5 to 6 | 33.06 | mm | 0.04 | printed | embodiment 1, f_theta |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table starts at the small liquid crystal display and ends at the eye. The patent prints
  neither the distance of the display nor that of the eye. The file has the object at infinity.
- The two printed focal lengths belong to the first two lenses together (f_r) and to the last lens
  (f_theta).
- The table was read by an AI from the text of the patent and traced before it was taken.
