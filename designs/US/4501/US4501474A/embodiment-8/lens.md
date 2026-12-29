# Microscope objective, 8 elements, 0.837 mm, NA 0.07

- lens: US4501474A/embodiment-8
- source: US4501474A
- example: Embodiment 8
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.837
- numerical_aperture: 0.07
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective". It has 8
elements with spherical surfaces only. The focal length is 0.837 mm, the numerical aperture on the
side of the specimen 0.07. The printed magnification is 2.5.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.11718.
- Field: image heights up to 0.064.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.1373 | 0.0717 | 1.497 / 81.61 | element 1, patent surface 13 |
| 2 | -0.1053 | 0.014 | 1.50048 / 65.99 | element 2, patent surface 12 |
| 3 | -2.7517 | 0.0023 | air | patent surface 11 |
| 4 | 0.0941 | 0.0116 | 1.74 / 31.7 | element 3, patent surface 10 |
| 5 | 0.0522 | 0.0408 | 1.497 / 81.61 | element 4, patent surface 9 |
| 6 | 0.0848 | 0.0204 | air | patent surface 8 |
| 7 | -0.1147 | 0.0116 | 1.55963 / 61.17 | element 5, patent surface 7 |
| 8 | 0.535 | 0.048 | 1.5927 / 35.29 | element 6, patent surface 6 |
| 9 | -0.2189 | 0.0546 | air | patent surface 5 |
| 10 | 0.2204 | 0.0118 | 1.6583 / 57.33 | element 7, patent surface 4 |
| 11 | 0.0699 | 0.1768 | air | patent surface 3 |
| 12 | -0.4461 | 0.0329 | 1.741 / 52.68 | element 8, patent surface 2 |
| 13 | -0.1393 | 0.14765 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.837 | mm | 0.00335 | printed | table or the text next to it |

## Printed but not compared

- Magnification 2.5: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives no working distance and no cover glass for this lens.
- The patent prints r6 = -0.535. The other examples have about a tenth of that, so it can be a
  misprint for -0.0535. The printed value is used here.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.07 gives an RMS wavefront error of 0.002
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent end at an image height of 0.16 in the scale of this table. The
  label has no name, but in that scale 0.16 fits the image height of 13 mm in the text. It is
  divided by the magnification of 2.5 here, because the light is traced backwards.
