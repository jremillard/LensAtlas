# Camera lens, 5 elements, 9.049967 mm

- lens: US6940661B2/embodiment
- source: US6940661B2
- example: Table in text.md in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.049967
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a digital still camera by Genius Electronic Optical, from the patent "Lens assembly of
camera". The stop stands in front of five glass lenses, all with spherical faces: a positive, a
negative and a positive one, then a cemented pair.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: 3.209208 mm diameter at the stop.
- Field: image heights up to 4.263435.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 5.90278 | 1.926396 | 1.8042 / 46.5 | element 1 |
| 3 | -40.63397 | 0.7110201 | air |  |
| 4 | -7.508348 | 0.5 | 1.69895 / 30.05 | element 2 |
| 5 | 6.090985 | 0.5541797 | air |  |
| 6 | -16.46019 | 2.186299 | 1.834 / 37.34 | element 3 |
| 7 | -6.182094 | 0.1 | air |  |
| 8 | 15.12758 | 0.5 | 1.74077 / 27.76 | element 4 |
| 9 | 4.547197 | 3.311205 | 1.7995 / 42.34 | element 5 |
| 10 | 125.0195 | 4.62589 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.049967 | mm | 0.0362 | printed | Table in text.md in text.md |
| bf | paraxial focus from the last surface |  | 4.62589 | mm | 0.055 | printed | Table in text.md in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints a diameter of 3.209208 mm for the aperture, that is F/2.82. The text prints a
  "height of the image" of 8.52687 mm. It is the whole height: with 4.26 mm from the axis (25
  degrees) the light is sharp over the field, and 8.53 mm from the axis (43 degrees) could not be
  reached at all.
- The cemented face between the elements 4 and 5 is printed twice, as R8 with the thickness 3.311205
  and as R9 with the thickness 0. The glass of R9 fills this thickness.
- The table was read by an AI from the text of the patent and traced before it was taken.
