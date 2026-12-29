# Microscope objective, 8 elements, 11.51 mm, NA 0.4

- lens: US3925910A/example-1
- source: US3925910A
- example: Example 1
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.51
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Company Limited from the patent "Objective lens systems
for use in microscopes". It has 8 elements with spherical surfaces only. The focal length is 11.51
mm, the numerical aperture on the side of the specimen 0.4. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.208.
- Field: image heights up to 0.76.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.782 | 1.7 | 1.6968 / 56.5 | element 1, patent surface 13 |
| 2 | 88.716 | 0.16 | air | patent surface 12 |
| 3 | 6.629 | 4.2 | 1.48656 / 84.5 | element 2, patent surface 11 |
| 4 | 63.654 | 1.62 | 1.64769 / 33.8 | element 3, patent surface 10 |
| 5 | 3.127 | 3.02 | air | patent surface 9 |
| 6 | -3.982 | 3.03 | 1.62588 / 35.7 | element 4, patent surface 8 |
| 7 | 11.03 | 3.44 | 1.618 / 63.4 | element 5, patent surface 7 |
| 8 | -6.923 | 0.28 | air | patent surface 6 |
| 9 | 14.127 | 2.14 | 1.48656 / 84.5 | element 6, patent surface 5 |
| 10 | -7.304 | 1.09 | 1.6398 / 34.6 | element 7, patent surface 4 |
| 11 | -15 | 0.11 | air | patent surface 3 |
| 12 | 6.007 | 1.93 | 1.788 / 47.5 | element 8, patent surface 2 |
| 13 | 16.437 | 5 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.51 | mm | 0.046 | printed | table or the text next to it |

## Printed but not compared

- Distance of 5 after the last surface: the paraxial focus is at 4.423. The specimen of the patent
  need not be in the focal plane, because the image can be at a finite distance, and rays far from
  the axis can focus at another place.
- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.4 gives an RMS wavefront error of 0.013
  waves on the axis, at the best focus, with the specimen at the printed working distance and the
  image at a finite distance. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 15.2, at a magnification of
  20, and the light is traced backwards here.
