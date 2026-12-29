# Microscope objective, 17 elements, 9 mm, NA 0.9

- lens: US6501603B2/embodiment-2
- source: US6501603B2
- example: Embodiment 2
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- numerical_aperture: 0.9
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective lens". It
has 17 elements with spherical surfaces only. The focal length is 9 mm, the numerical aperture on
the side of the specimen 0.9. The printed magnification is 20. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 16.2.
- Field: image heights up to 0.55.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.9255 | 4.1005 | 1.62004 / 36.27 | element 1, patent surface 27 |
| 2 | 45.357 | 3.0344 | 1.51633 / 64.14 | element 2, patent surface 26 |
| 3 | 8.0054 | 5.3 | air | patent surface 25 |
| 4 | -8.8947 | 1.5 | 1.52944 / 51.72 | element 3, patent surface 24 |
| 5 | 27.3967 | 5.65 | 1.43875 / 94.99 | element 4, patent surface 23 |
| 6 | -10.4156 | 0.15 | air | patent surface 22 |
| 7 | 13.3368 | 3.4676 | 1.497 / 81.14 | element 5, patent surface 21 |
| 8 | 20.995 | 0.2 | air | patent surface 20 |
| 9 | 9.7286 | 6.65 | 1.43875 / 94.99 | element 6, patent surface 19 |
| 10 | -14.6373 | 1.45 | 1.52944 / 51.72 | element 7, patent surface 18 |
| 11 | 6.245 | 5.8619 | air | patent surface 17 |
| 12 | -6.2181 | 1.5 | 1.6134 / 43.84 | element 8, patent surface 16 |
| 13 | 151.8782 | 5.6132 | 1.43875 / 94.99 | element 9, patent surface 15 |
| 14 | -11.647 | 0.15 | air | patent surface 14 |
| 15 | -86.7269 | 5.9843 | 1.43875 / 94.99 | element 10, patent surface 13 |
| 16 | -12.701 | 0.15 | air | patent surface 12 |
| 17 | 20.1886 | 7.5905 | 1.43875 / 94.99 | element 11, patent surface 11 |
| 18 | -16.2153 | 2 | 1.755 / 52.32 | element 12, patent surface 10 |
| 19 | -128.2655 | 0.5 | air | patent surface 9 |
| 20 | 16.3873 | 1.95 | 1.52944 / 51.72 | element 13, patent surface 8 |
| 21 | 10.4587 | 6 | 1.497 / 81.14 | element 14, patent surface 7 |
| 22 | -73.1879 | 0.15 | air | patent surface 6 |
| 23 | 8.0909 | 3 | 1.56907 / 71.3 | element 15, patent surface 5 |
| 24 | 8.6328 | 0.2 | air | patent surface 4 |
| 25 | 5.6288 | 3.7143 | 1.755 / 52.32 | element 16, patent surface 3 |
| 26 | 2.297 | 1.61 | 1.45853 / 67.94 | element 17, patent surface 2 |
| 27 | infinity | 2.05 | 1.333 / 55.79 | patent surface 1, water, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.036 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.05 | mm | 0.0082 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.9 gives an RMS wavefront error of 0.016
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 11, at a magnification of 20,
  and the light is traced backwards here.
