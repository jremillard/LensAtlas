# Stereo microscope objective, 12 elements, 36 mm, NA 0.28

- lens: US6226119B1/table-1
- source: US6226119B1
- example: Table 1
- type: stereo microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- numerical_aperture: 0.28
- wavelength_um: 0.5876
- reading: program

## Description

A stereo microscope objective by Olympus Optical Co., Ltd. from the patent "High-magnification
objective optical system for binocular stereomicroscopes". It has 12 elements with spherical
surfaces only. The focal length is 36 mm, the numerical aperture on the side of the specimen 0.28.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 20.16.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.04 | 6.8 | 1.48479 / 70.21 | element 1, patent surface 21 |
| 2 | -248.625 | 4.3 | air | patent surface 20 |
| 3 | -51.848 | 5.5 | 1.6445 / 40.82 | element 2, patent surface 19 |
| 4 | 33.156 | 21.3 | 1.65016 / 39.39 | element 3, patent surface 18 |
| 5 | -59.222 | 2.1 | air | patent surface 17 |
| 6 | 110.616 | 11.3 | 1.497 / 81.61 | element 4, patent surface 16 |
| 7 | -55.905 | 5.5 | 1.6445 / 40.82 | element 5, patent surface 15 |
| 8 | 55.905 | 1.1 | air | patent surface 14 |
| 9 | 65.473 | 9.8 | 1.6228 / 57.04 | element 6, patent surface 13 |
| 10 | -137.71 | 2 | air | patent surface 12 |
| 11 | 85.233 | 9.9 | 1.72342 / 37.95 | element 7, patent surface 11 |
| 12 | -32.302 | 4 | 1.755 / 52.33 | element 8, patent surface 10 |
| 13 | 6321.393 | 2.7 | air | patent surface 9 |
| 14 | -64.339 | 3.4 | 1.7185 / 33.52 | element 9, patent surface 8 |
| 15 | 43.481 | 22.3 | 1.497 / 81.61 | element 10, patent surface 7 |
| 16 | -39.243 | 0.13 | air | patent surface 6 |
| 17 | 15.96 | 8.627 | 1.497 / 81.54 | element 11, patent surface 5 |
| 18 | -35.527 | 2.198 | 1.79952 / 42.22 | element 12, patent surface 4 |
| 19 | -133.821 | 1.5 | air | patent surface 3 |
| 20 | infinity | 4 | 1.52287 / 59.89 | patent surface 2 |
| 21 | infinity | 6.51666 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | table or the text next to it |

## Printed but not compared

- Working distance 6.4634: not a property of the lens alone, because it depends on the tube length
  or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
