# Microscope objective, 15 elements, 20 mm, NA 0.85

- lens: US12710633B2/example-2
- source: US12710633B2
- example: Example 2
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- numerical_aperture: 0.85
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens, microscope
device, and microscope optical system". It has 15 elements with spherical surfaces only. The focal
length is 20 mm, the numerical aperture on the side of the specimen 0.85. The printed magnification
is 10. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 34.
- Field: image heights up to 1.25.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.266 | 9 | 1.7495 / 35.33 | element 1, patent surface 23 |
| 2 | 120.465 | 1.5 | 1.5407 / 46.97 | element 2, patent surface 22 |
| 3 | 17.876 | 9 | air | patent surface 21 |
| 4 | -36.639 | 3.5 | 1.816 / 46.59 | element 3, patent surface 20 |
| 5 | 31.604 | 8 | 1.4978 / 82.57 | element 4, patent surface 19 |
| 6 | -75.627 | 0.3 | air | patent surface 18 |
| 7 | 40.229 | 8.5 | 1.4978 / 82.57 | element 5, patent surface 17 |
| 8 | -74.995 | 0.2 | air | patent surface 16 |
| 9 | 36.256 | 10.5 | 1.4339 / 95.25 | element 6, patent surface 15 |
| 10 | -41.499 | 1.5 | 1.816 / 46.62 | element 7, patent surface 14 |
| 11 | -284.159 | 0.2 | air | patent surface 13 |
| 12 | 70.031 | 7.8 | 1.4978 / 82.57 | element 8, patent surface 12 |
| 13 | -54.987 | 1.2 | 1.623 / 58.12 | element 9, patent surface 11 |
| 14 | 39.999 | 7 | 1.4978 / 82.57 | element 10, patent surface 10 |
| 15 | -66.659 | 0.2 | air | patent surface 9 |
| 16 | 19.999 | 8 | 1.5691 / 71.31 | element 11, patent surface 8 |
| 17 | -49.596 | 1.2 | 1.734 / 51.51 | element 12, patent surface 7 |
| 18 | 40.27 | 0.2 | air | patent surface 6 |
| 19 | 22 | 4.5 | 1.618 / 63.34 | element 13, patent surface 5 |
| 20 | 35.409 | 0.2 | air | patent surface 4 |
| 21 | 8.975 | 6 | 2.001 / 29.12 | element 14, patent surface 3 |
| 22 | 3.31 | 3 | 1.4585 / 67.85 | element 15, patent surface 2 |
| 23 | infinity | 2.57 | 1.33 | patent surface 1, water, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.57 | mm | 0.0103 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.85 gives an RMS wavefront error of 0.019
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 10.
