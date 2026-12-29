# Microscope objective, 13 elements, 2 mm, NA 1.3

- lens: US5978147A/example-1
- source: US5978147A
- example: Example 1
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- numerical_aperture: 1.3
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Immersion microscope objective". It has
13 elements with spherical surfaces only. The focal length is 2 mm, the numerical aperture on the
side of the specimen 1.3. The printed magnification is 100. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.2.
- Field: image heights up to 0.09.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.6101 | 1.75 | 1.57501 / 41.421 | element 1, patent surface 22 |
| 2 | -63.011 | 6.9 | air | patent surface 21 |
| 3 | -136.255 | 1 | 1.51823 / 58.903 | element 2, patent surface 20 |
| 4 | 2.4297 | 1.95 | air | patent surface 19 |
| 5 | -2.8018 | 7.65 | 1.52682 / 51.352 | element 3, patent surface 18 |
| 6 | 29.51 | 4.1 | 1.49782 / 82.516 | element 4, patent surface 17 |
| 7 | -8.2497 | 2 | air | patent surface 16 |
| 8 | 28.095 | 4.35 | 1.43385 / 95.247 | element 5, patent surface 15 |
| 9 | -10.7507 | 0.9 | 1.61266 / 44.405 | element 6, patent surface 14 |
| 10 | 14.7404 | 4.85 | 1.43385 / 95.247 | element 7, patent surface 13 |
| 11 | -21.1997 | 0.2 | air | patent surface 12 |
| 12 | 15.3747 | 7.2 | 1.43385 / 95.247 | element 8, patent surface 11 |
| 13 | -11.8003 | 0.9 | 1.52682 / 51.352 | element 9, patent surface 10 |
| 14 | 849.83 | 0.15 | air | patent surface 9 |
| 15 | 16.2608 | 3.55 | 1.49782 / 82.516 | element 10, patent surface 8 |
| 16 | -81.535 | 0.15 | air | patent surface 7 |
| 17 | 8.2704 | 3.1 | 1.49782 / 82.516 | element 11, patent surface 6 |
| 18 | 17.0995 | 0.1 | air | patent surface 5 |
| 19 | 4.6102 | 2.8 | 1.49782 / 82.516 | element 12, patent surface 4 |
| 20 | 5.4502 | 0.1 | air | patent surface 3 |
| 21 | 2.4297 | 2.65 | 1.51823 / 58.903 | element 13, patent surface 2 |
| 22 | infinity | 0.24 | 1.51536 / 41.361 | patent surface 1, immersion oil |
| 23 | infinity | 0.17 | 1.52216 / 58.802 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.008 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent shows the coma up to an image height of 9 at a magnification of 100.
