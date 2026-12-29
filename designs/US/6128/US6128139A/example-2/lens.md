# Microscope objective, 5 elements, 20 mm, NA 0.25

- lens: US6128139A/example-2
- source: US6128139A
- example: Example 2
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Microscope objective lens". It has 5
elements with spherical surfaces only. The focal length is 20 mm, the numerical aperture on the side
of the specimen 0.25. The printed magnification is 10.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10.
- Field: image heights up to 1.1.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.6048 | 3.1 | 1.62 / 54 | element 1, patent surface 8 |
| 2 | -18.6232 | 1.85 | 1.8 / 40.9 | element 2, patent surface 7 |
| 3 | 124.8639 | 17.75 | air | patent surface 6 |
| 4 | 56.301 | 2.55 | 1.8 / 46.7 | element 3, patent surface 5 |
| 5 | -38.5033 | 1 | air | patent surface 4 |
| 6 | 11.6705 | 3.3 | 1.62 / 60.1 | element 4, patent surface 3 |
| 7 | -41.8732 | 5 | 1.8 / 25.4 | element 5, patent surface 2 |
| 8 | 13.6302 | 6.503 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | table or the text next to it |

## Printed but not compared

- Distance of 6.503 after the last surface: the paraxial focus is at 6.5692. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.25 gives an RMS wavefront error of 0.021
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 11, at a magnification of 10,
  and the light is traced backwards here.
