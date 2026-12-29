# Microscope objective, 4 elements, 43 mm, NA 0.1

- lens: US4045126A/table-ii
- source: US4045126A
- example: Table II
- type: microscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 43
- numerical_aperture: 0.1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by American Optical Corporation from the patent "Two-element microscope
objective". It has 4 elements with spherical surfaces only. The focal length is 43 mm, the numerical
aperture on the side of the specimen 0.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.6.
- Field: image heights up to 3.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.045 | 3.25 | 1.48743 / 70.4 | element 1, patent surface 6 |
| 2 | -18.07 | 1.75 | 1.78446 / 25.74 | element 2, patent surface 5 |
| 3 | -41.48 | 20.756 | air | patent surface 4 |
| 4 | -11.635 | 1.75 | 1.51867 / 64.45 | element 3, patent surface 3 |
| 5 | 11.06 | 2 | 1.78446 / 25.74 | element 4, patent surface 2 |
| 6 | 187.62 | 10.32938 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | text: B = 43 mm, the scale of the lens. The patent does not call it the focal length |

## Printed but not compared

- Distance from the object plane to the first surface: 10.3914.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints an image field with the diameter 24 and a magnification of 4.
