# Microscope objective, 14 elements, 1.8277 mm, NA 1.3

- lens: US3700311A/lens-1
- source: US3700311A
- example: Lens table 1 of the patent
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8277
- numerical_aperture: 1.3
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by American Optical Corporation from the patent "EIGHT COMPONENT 100X
MICROSCOPE OBJECTIVE". It has 14 elements with spherical surfaces only. The focal length is 1.8277
mm, the numerical aperture on the side of the specimen 1.3. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.752.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.675 | 2.5 | 1.78446 / 25.75 | element 1, patent surface 22 |
| 2 | -7.675 | 1 | 1.78833 / 50.47 | element 2, patent surface 21 |
| 3 | 3.376 | 1.796 | air | patent surface 20 |
| 4 | -4.8 | 4.2 | 1.72029 / 34.59 | element 3, patent surface 19 |
| 5 | -10.831 | 0.1 | air | patent surface 18 |
| 6 | 10.831 | 1.2 | 1.66983 / 39.19 | element 4, patent surface 17 |
| 7 | 10.831 | 3.8 | 1.43381 / 94.92 | element 5, patent surface 16 |
| 8 | -10.831 | 0.1 | air | patent surface 15 |
| 9 | -26.265 | 1.2 | 1.72029 / 34.59 | element 6, patent surface 14 |
| 10 | 10.831 | 4.3 | 1.43381 / 94.92 | element 7, patent surface 13 |
| 11 | -9.3 | 0.1 | air | patent surface 12 |
| 12 | 13.452 | 4.1 | 1.43381 / 94.92 | element 8, patent surface 11 |
| 13 | -6.925 | 1.2 | 1.65002 / 39.13 | element 9, patent surface 10 |
| 14 | 22.77 | 0.1 | air | patent surface 9 |
| 15 | 7.675 | 4.7 | 1.43381 / 94.92 | element 10, patent surface 8 |
| 16 | -7.675 | 1.2 | 1.72029 / 34.59 | element 11, patent surface 7 |
| 17 | -14.49 | 0.3 | air | patent surface 6 |
| 18 | 6.18 | 2.04 | 1.78833 / 50.47 | element 12, patent surface 5 |
| 19 | 11.187 | 0.02 | air | patent surface 4 |
| 20 | 2.788 | 2.92 | 1.96028 / 34.91 | element 13, patent surface 3 |
| 21 | 1.6535 | 0.53 | 1.517 / 64.54 | element 14, patent surface 2 |
| 22 | infinity | 0.37005 | 1.515 / 43 | patent surface 1, immersion oil, index assumed, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8277 | mm | 0.00731 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not give the index of the immersion oil. The value here is a usual one. No
  expected value depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.3 gives an RMS wavefront error of 0.120
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
