# Microscope objective, 16 elements, 1.8009 mm, NA 1.5

- lens: US10859808B2/table-1
- source: US10859808B2
- example: Table 1
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8009
- numerical_aperture: 1.5
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Microscope objective". It has 16
elements with spherical surfaces only. The focal length is 1.8009 mm, the numerical aperture on the
side of the specimen 1.5. The printed magnification is 99.9417. It is an immersion objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.4027.
- Field: image heights up to 0.11.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.7507 | 2.15 | 1.7434 / 32.33 | element 1, patent surface 27 |
| 2 | 73.7044 | 2.7515 | air | patent surface 26 |
| 3 | -24.0146 | 1 | 1.64132 / 42.41 | element 2, patent surface 25 |
| 4 | 2.6281 | 1.85 | air | patent surface 24 |
| 5 | -2.5913 | 3.41 | 1.75844 / 52.32 | element 3, patent surface 23 |
| 6 | 13.6914 | 3.52 | 1.57098 / 71.3 | element 4, patent surface 22 |
| 7 | -5.5353 | 0.3744 | air | patent surface 21 |
| 8 | -83.4717 | 0.75 | 1.64132 / 42.41 | element 5, patent surface 20 |
| 9 | 30.8626 | 2.73 | 1.43986 / 94.66 | element 6, patent surface 19 |
| 10 | -10.0255 | 0.8904 | air | patent surface 18 |
| 11 | 20.0544 | 0.75 | 1.64132 / 42.41 | element 7, patent surface 17 |
| 12 | 6.6481 | 5.51 | 1.43986 / 94.66 | element 8, patent surface 16 |
| 13 | -8.4747 | 0.75 | 1.75844 / 52.32 | element 9, patent surface 15 |
| 14 | -78.1 | 0.2099 | air | patent surface 14 |
| 15 | 10.205 | 4.72 | 1.43986 / 94.66 | element 10, patent surface 13 |
| 16 | -20.7526 | 0.95 | 1.64132 / 42.41 | element 11, patent surface 12 |
| 17 | 8.2672 | 6.68 | 1.43986 / 94.66 | element 12, patent surface 11 |
| 18 | -13.7087 | 0.15 | air | patent surface 10 |
| 19 | 27.2881 | 2.21 | 1.57098 / 71.3 | element 13, patent surface 9 |
| 20 | -48.4017 | 0.2203 | air | patent surface 8 |
| 21 | 8.3325 | 3.39 | 1.57098 / 71.3 | element 14, patent surface 7 |
| 22 | 36.6893 | 0.12 | air | patent surface 6 |
| 23 | 2.9038 | 3.26 | 1.75844 / 52.32 | element 15, patent surface 5 |
| 24 | 2.9072 | 0.75 | 1.52033 / 58.9 | element 16, patent surface 4 |
| 25 | infinity | 0.15 | 1.51793 / 41 | patent surface 3 |
| 26 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 2 |
| 27 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8009 | mm | 0.0072 | printed | printed magnification 99.9417, with a tube lens of f = 179.99 mm, which the patent names |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.5 gives an RMS wavefront error of 0.002
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 11, at a magnification of
  100, and the light is traced backwards here.
