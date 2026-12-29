# Microscope objective, 6 elements, 10 mm, NA 0.4

- lens: US5808807A/embodiment-3
- source: US5808807A
- example: Embodiment 3
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- numerical_aperture: 0.4
- half_field_deg: 3.576
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Microscope objective lens with cemented
biconvex triplet". It has 6 elements with spherical surfaces only. The focal length is 10 mm, the
numerical aperture on the side of the specimen 0.4. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.
- Half field: 3.576 degrees.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.923 | 2.6 | 1.5517 / 46.6 | element 1, patent surface 11 |
| 2 | -15.195 | 2.2 | 1.744 / 44.7 | element 2, patent surface 10 |
| 3 | -184.417 | 26.016 | air | patent surface 9 |
| 4 | 13.6 | 2.5 | 1.744 / 44.7 | element 3, patent surface 8 |
| 5 | -107.358 | 1.5 | 1.8046 / 25.5 | element 4, patent surface 7 |
| 6 | 6.791 | 2.5 | 1.6332 / 57.8 | element 5, patent surface 6 |
| 7 | -37.177 | 0.1 | air | patent surface 5 |
| 8 | 5.045 | 6 | 1.744 / 44.7 | element 6, patent surface 4 |
| 9 | 3.743 | 1.12 | air | patent surface 3 |
| 10 | infinity | 0.17 | 1.5222 / 58.8 | patent surface 2 |
| 11 | infinity | 0.09945 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | table or the text next to it |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.4 gives an RMS wavefront error of 0.016
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to this angle.
