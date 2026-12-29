# Microscope objective, 17 elements, 3.35 mm, NA 1.3

- lens: US12693507B2/example-2
- source: US12693507B2
- example: Example 2
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.35
- numerical_aperture: 1.3
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens, microscope
optical system, and microscope device". It has 17 elements with spherical surfaces only. The focal
length is 3.35 mm, the numerical aperture on the side of the specimen 1.3. The printed magnification
is 60. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.71.
- Field: image heights up to 0.2083.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.618 | 1 | 1.6638 / 27.35 | element 1, patent surface 28 |
| 2 | 4.874 | 4.45 | 1.8548 / 24.8 | element 2, patent surface 27 |
| 3 | 20.799 | 1 | 1.883 / 40.69 | element 3, patent surface 26 |
| 4 | 5.941 | 4.38 | air | patent surface 25 |
| 5 | -3.579 | 3.11 | 1.8061 / 33.34 | element 4, patent surface 24 |
| 6 | -155.535 | 4.44 | 1.4978 / 82.57 | element 5, patent surface 23 |
| 7 | -6.131 | 0.2 | air | patent surface 22 |
| 8 | -14.492 | 1 | 1.7321 / 46.18 | element 6, patent surface 21 |
| 9 | 19.624 | 6.26 | 1.4339 / 95.25 | element 7, patent surface 20 |
| 10 | -13.846 | 0.65 | air | patent surface 19 |
| 11 | 22.754 | 8.1 | 1.4339 / 95.25 | element 8, patent surface 18 |
| 12 | -10.896 | 1 | 1.7432 / 49.26 | element 9, patent surface 17 |
| 13 | -25.329 | 0.2 | air | patent surface 16 |
| 14 | 16.828 | 8.17 | 1.4339 / 95.25 | element 10, patent surface 15 |
| 15 | -25.009 | 0.6 | 1.673 / 38.26 | element 11, patent surface 14 |
| 16 | -94.36 | 0.2 | air | patent surface 13 |
| 17 | 14.741 | 7.53 | 1.4978 / 82.57 | element 12, patent surface 12 |
| 18 | -20.763 | 1 | 1.6127 / 44.46 | element 13, patent surface 11 |
| 19 | 47.667 | 1.6 | 1.6638 / 27.35 | element 14, patent surface 10 |
| 20 | 74.406 | 0.2 | air | patent surface 9 |
| 21 | 9.123 | 3.19 | 1.4978 / 82.57 | element 15, patent surface 8 |
| 22 | 17.836 | 0.2 | air | patent surface 7 |
| 23 | 4.018 | 4.09 | 1.9538 / 32.33 | element 16, patent surface 6 |
| 24 | 1.95 | 0.71 | 1.4585 / 67.85 | element 17, patent surface 5 |
| 25 | infinity | 0.1 | 1.3985 / 51.24 | patent surface 4 |
| 26 | infinity | 0.17 | 1.5244 / 54.28 | patent surface 3 |
| 27 | infinity | 0.23 | 1.3985 / 51.24 | patent surface 2 |
| 28 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.35 | mm | 0.0134 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.33 and magnification 60: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.3 gives an RMS wavefront error of 0.017
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 12.5, at a magnification of
  60, and the light is traced backwards here.
