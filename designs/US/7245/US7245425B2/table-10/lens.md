# Microscope objective, 10 elements, 10 mm, NA 0.65

- lens: US7245425B2/table-10
- source: US7245425B2
- example: Table 10
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- numerical_aperture: 0.65
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Microscope optical system and
microscope objective lens". It has 10 elements with spherical surfaces only. The focal length is 10
mm, the numerical aperture on the side of the specimen 0.65. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 13.
- Field: image heights up to 0.55.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.51 | 1.7 | 1.6133 / 44.3 | element 1, patent surface 17 |
| 2 | 18.48 | 5.5 | 1.8052 / 25.4 | element 2, patent surface 16 |
| 3 | -42.003 | 11.05 | air | patent surface 15 |
| 4 | -218.7 | 1.8 | 1.6133 / 44.3 | element 3, patent surface 14 |
| 5 | 18.46 | 9 | 1.4978 / 82.5 | element 4, patent surface 13 |
| 6 | -13.67 | 2 | 1.8466 / 23.8 | element 5, patent surface 12 |
| 7 | -24.04 | 0.1 | air | patent surface 11 |
| 8 | 23.34 | 8.4 | 1.4978 / 82.5 | element 6, patent surface 10 |
| 9 | -19.29 | 1.8 | 1.6133 / 44.3 | element 7, patent surface 9 |
| 10 | 37.996 | 4.3 | 1.569 / 71.3 | element 8, patent surface 8 |
| 11 | -37.996 | 0.2 | air | patent surface 7 |
| 12 | 14.498 | 4.2 | 1.6204 / 60.3 | element 9, patent surface 6 |
| 13 | 22.997 | 0.1 | air | patent surface 5 |
| 14 | 9.4004 | 6.5 | 1.804 / 46.6 | element 10, patent surface 4 |
| 15 | 7.8 | 5.1 | air | patent surface 3 |
| 16 | infinity | 0.17 | 1.523 / 58.7 | patent surface 2, cover glass, index assumed |
| 17 | infinity | -0.00389 | air | patent surface 1, to the paraxial focus |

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

- The patent calls the first space of its table a cover glass but prints no index. 1.523 is the
  usual value.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.65 gives an RMS wavefront error of 0.282
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 11, at a magnification of 20,
  and the light is traced backwards here.
