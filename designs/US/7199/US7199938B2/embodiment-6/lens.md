# Microscope objective, 14 elements, 1.8 mm, NA 1.41

- lens: US7199938B2/embodiment-6
- source: US7199938B2
- example: Embodiment 6
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- numerical_aperture: 1.41
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Immersion objective lens system for
microscope". It has 14 elements with spherical surfaces only. The focal length is 1.8 mm, the
numerical aperture on the side of the specimen 1.41. The printed magnification is 100. It is an
immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.076.
- Field: image heights up to 0.11.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.6332 | 2.5037 | 1.673 / 38.15 | element 1, patent surface 21 |
| 2 | -19.1455 | 4.3439 | 1.51633 / 64.14 | element 2, patent surface 20 |
| 3 | 1.9011 | 1.4279 | air | patent surface 19 |
| 4 | -2.6129 | 1 | 1.63775 / 42.41 | element 3, patent surface 18 |
| 5 | 6.5137 | 5.0271 | 1.497 / 81.14 | element 4, patent surface 17 |
| 6 | -5.881 | 1.1811 | air | patent surface 16 |
| 7 | -45.7638 | 1.3244 | 1.63775 / 42.41 | element 5, patent surface 15 |
| 8 | 9.4148 | 7.121 | 1.497 / 81.14 | element 6, patent surface 14 |
| 9 | -8.2025 | 0.43 | air | patent surface 13 |
| 10 | 25.5869 | 1.0025 | 1.755 / 52.32 | element 7, patent surface 12 |
| 11 | 7.3237 | 4.2461 | 1.43875 / 94.93 | element 8, patent surface 11 |
| 12 | -29.7704 | 0.7 | air | patent surface 10 |
| 13 | 9.4127 | 4.6807 | 1.43875 / 94.93 | element 9, patent surface 9 |
| 14 | -12.185 | 1.2562 | 1.755 / 52.32 | element 10, patent surface 8 |
| 15 | 10.1831 | 5.2135 | 1.43875 / 94.93 | element 11, patent surface 7 |
| 16 | -9.0854 | 0.9342 | air | patent surface 6 |
| 17 | 5.1719 | 3.8685 | 1.497 / 81.14 | element 12, patent surface 5 |
| 18 | 14.3487 | 0.4937 | air | patent surface 4 |
| 19 | 1.8319 | 1.69 | 1.7725 / 49.6 | element 13, patent surface 3 |
| 20 | 2.3056 | 0.6 | 1.51633 / 64.14 | element 14, patent surface 2 |
| 21 | infinity | 0.13 | 1.51548 / 43.1 | patent surface 1, immersion oil |
| 22 | infinity | 0.17 | 1.521 / 56 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 11, at a magnification of
  100, and the light is traced backwards here.
