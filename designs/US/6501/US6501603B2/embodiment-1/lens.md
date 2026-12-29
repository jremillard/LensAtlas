# Microscope objective, 15 elements, 9 mm, NA 0.8

- lens: US6501603B2/embodiment-1
- source: US6501603B2
- example: Embodiment 1
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- numerical_aperture: 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective lens". It
has 15 elements with spherical surfaces only. The focal length is 9 mm, the numerical aperture on
the side of the specimen 0.8. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 14.4.
- Field: image heights up to 0.55.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.9456 | 4.3 | 1.59551 / 39.29 | element 1, patent surface 24 |
| 2 | 275.8289 | 4.2061 | 1.58313 / 59.38 | element 2, patent surface 23 |
| 3 | 9.5247 | 7.7007 | air | patent surface 22 |
| 4 | -8.0217 | 1.3 | 1.5213 / 52.55 | element 3, patent surface 21 |
| 5 | 15.1795 | 5.293 | 1.497 / 81.14 | element 4, patent surface 20 |
| 6 | -10.0545 | 0.15 | air | patent surface 19 |
| 7 | 33.7967 | 4.0077 | 1.56907 / 71.3 | element 5, patent surface 18 |
| 8 | 117.7917 | 0.2 | air | patent surface 17 |
| 9 | 15.2713 | 5.6154 | 1.497 / 81.14 | element 6, patent surface 16 |
| 10 | -10.5297 | 1.25 | 1.52944 / 51.72 | element 7, patent surface 15 |
| 11 | 11.5515 | 6.4169 | air | patent surface 14 |
| 12 | -6.3567 | 1.38 | 1.52944 / 51.72 | element 8, patent surface 13 |
| 13 | 46.1798 | 5.15 | 1.497 / 81.14 | element 9, patent surface 12 |
| 14 | -12.4106 | 0.2 | air | patent surface 11 |
| 15 | 65.8633 | 4.2443 | 1.56907 / 71.3 | element 10, patent surface 10 |
| 16 | -16.6372 | 0.2 | air | patent surface 9 |
| 17 | 16.7495 | 5.15 | 1.43875 / 94.99 | element 11, patent surface 8 |
| 18 | -16.0509 | 1.4 | 1.755 / 52.32 | element 12, patent surface 7 |
| 19 | 11.8551 | 4.65 | 1.43875 / 94.99 | element 13, patent surface 6 |
| 20 | -14.8325 | 0.15 | air | patent surface 5 |
| 21 | 6.7964 | 3.5 | 1.56907 / 71.3 | element 14, patent surface 4 |
| 22 | 8.2501 | 0.2 | air | patent surface 3 |
| 23 | 5.4698 | 4.8257 | 1.755 / 52.32 | element 15, patent surface 2 |
| 24 | 4.8742 | 1.4 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.036 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.4 | mm | 0.051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.8 gives an RMS wavefront error of 0.007
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 11, at a magnification of 20,
  and the light is traced backwards here.
