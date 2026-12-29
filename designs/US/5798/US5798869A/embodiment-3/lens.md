# Microscope objective, 13 elements, 5 mm, NA 1

- lens: US5798869A/embodiment-3
- source: US5798869A
- example: Embodiment 3
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- numerical_aperture: 1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Immersion-type microscope objective
lens". It has 13 elements with spherical surfaces only. The focal length is 5 mm, the numerical
aperture on the side of the specimen 1. The printed magnification is 40. It is an immersion
objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10.
- Field: image heights up to 0.3125.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.386 | 5 | 1.56384 / 60.69 | element 1, patent surface 19 |
| 2 | 17.707 | 6 | 1.68893 / 31.08 | element 2, patent surface 18 |
| 3 | -26.604 | 12.4 | air | patent surface 17 |
| 4 | -563.685 | 1.8 | 1.60342 / 38.03 | element 3, patent surface 16 |
| 5 | 17.653 | 6.7 | 1.43385 / 95.25 | element 4, patent surface 15 |
| 6 | -13.649 | 1.3 | 1.60342 / 38.03 | element 5, patent surface 14 |
| 7 | -40.212 | 0.1 | air | patent surface 13 |
| 8 | 28.734 | 5 | 1.43385 / 95.25 | element 6, patent surface 12 |
| 9 | -25.052 | 1 | 1.552 / 49.71 | element 7, patent surface 11 |
| 10 | 44.231 | 3.8 | 1.49782 / 82.52 | element 8, patent surface 10 |
| 11 | -38.463 | 0.1 | air | patent surface 9 |
| 12 | 16.874 | 5.7 | 1.43385 / 95.25 | element 9, patent surface 8 |
| 13 | -19.412 | 1.5 | 1.60342 / 38.03 | element 10, patent surface 7 |
| 14 | -108.446 | 0.15 | air | patent surface 6 |
| 15 | 8.641 | 4 | 1.49782 / 82.52 | element 11, patent surface 5 |
| 16 | 24.557 | 0.2 | air | patent surface 4 |
| 17 | 5.584 | 6 | 1.77073 / 50.22 | element 12, patent surface 3 |
| 18 | 1.031 | 0.65 | 1.51823 / 58.9 | element 13, patent surface 2 |
| 19 | infinity | 0.1713 | 1.51536 / 41.36 | patent surface 1, immersion oil |
| 20 | infinity | 0.17 | 1.523 / 58.7 | cover glass, index assumed, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.02 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the cover glass is not printed next to the lens. 1.523 is the usual value. No
  expected value of the lens itself depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 12.5, at a magnification of
  40, and the light is traced backwards here.
