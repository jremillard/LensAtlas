# Microscope objective, 17 elements, 3.34 mm, NA 1.3

- lens: US12693507B2/example-1
- source: US12693507B2
- example: Example 1
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.34
- numerical_aperture: 1.3
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens, microscope
optical system, and microscope device". It has 17 elements with spherical surfaces only. The focal
length is 3.34 mm, the numerical aperture on the side of the specimen 1.3. The printed magnification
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.684.
- Field: image heights up to 0.2083.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.336 | 5 | 1.8 / 29.84 | element 1, patent surface 29 |
| 2 | -12.514 | 0.85 | 1.66382 / 27.35 | element 2, patent surface 28 |
| 3 | -74.32 | 0.9 | 1.7 / 48.1 | element 3, patent surface 27 |
| 4 | 4.497 | 3.01 | air | patent surface 26 |
| 5 | -3.61 | 7.24 | 1.85026 / 32.35 | element 4, patent surface 25 |
| 6 | -68.128 | 4.26 | 1.43425 / 94.77 | element 5, patent surface 24 |
| 7 | -7.224 | 0.2 | air | patent surface 23 |
| 8 | -15.117 | 0.85 | 1.73211 / 46.18 | element 6, patent surface 22 |
| 9 | 29.055 | 4.7 | 1.43425 / 94.77 | element 7, patent surface 21 |
| 10 | -12.668 | 0.9 | air | patent surface 20 |
| 11 | 24.461 | 7.53 | 1.43385 / 95.25 | element 8, patent surface 19 |
| 12 | -11.28 | 0.85 | 1.7432 / 49.26 | element 9, patent surface 18 |
| 13 | -27.743 | 0.2 | air | patent surface 17 |
| 14 | 31.348 | 2.18 | 1.79504 / 28.69 | element 10, patent surface 16 |
| 15 | 58.693 | 0.2 | air | patent surface 15 |
| 16 | 14.74 | 8.17 | 1.43385 / 95.25 | element 11, patent surface 14 |
| 17 | -21.429 | 0.6 | 1.673 / 38.26 | element 12, patent surface 13 |
| 18 | 50.85 | 0.2 | air | patent surface 12 |
| 19 | 14.628 | 7.11 | 1.49782 / 82.57 | element 13, patent surface 11 |
| 20 | -16.911 | 0.95 | 1.55298 / 55.07 | element 14, patent surface 10 |
| 21 | -103.938 | 0.2 | air | patent surface 9 |
| 22 | 6.923 | 3.36 | 1.49782 / 82.57 | element 15, patent surface 8 |
| 23 | 9.727 | 0.15 | air | patent surface 7 |
| 24 | 3.746 | 3.44 | 1.95375 / 32.33 | element 16, patent surface 6 |
| 25 | 2.033 | 0.7 | 1.4585 / 67.85 | element 17, patent surface 5 |
| 26 | infinity | 0.1 | 1.39847 / 51.24 | patent surface 4 |
| 27 | infinity | 0.17 | 1.52439 / 54.28 | patent surface 3 |
| 28 | infinity | 0.23 | 1.39847 / 51.24 | patent surface 2 |
| 29 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.34 | mm | 0.0134 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.33 and magnification 60: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.3 gives an RMS wavefront error of 0.038
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 12.5, at a magnification of
  60, and the light is traced backwards here.
