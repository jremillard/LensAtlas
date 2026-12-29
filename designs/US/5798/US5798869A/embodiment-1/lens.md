# Microscope objective, 11 elements, 5 mm, NA 1

- lens: US5798869A/embodiment-1
- source: US5798869A
- example: Embodiment 1
- type: microscope objective
- elements: 11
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
lens". It has 11 elements with spherical surfaces only. The focal length is 5 mm, the numerical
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
| 1 | -11.23 | 5.6 | 1.52682 / 51.35 | element 1, patent surface 17 |
| 2 | 15.077 | 6.9 | 1.6175 / 30.83 | element 2, patent surface 16 |
| 3 | -25.968 | 12.5 | air | patent surface 15 |
| 4 | -188.206 | 1.7 | 1.52682 / 51.35 | element 3, patent surface 14 |
| 5 | 18.275 | 7 | 1.43385 / 95.25 | element 4, patent surface 13 |
| 6 | -18.275 | 1.7 | 1.74 / 28.19 | element 5, patent surface 12 |
| 7 | -32.616 | 0.2 | air | patent surface 11 |
| 8 | 20.151 | 6.3 | 1.43385 / 95.25 | element 6, patent surface 10 |
| 9 | -16.097 | 1.5 | 1.7552 / 27.61 | element 7, patent surface 9 |
| 10 | -55.24 | 1 | air | patent surface 8 |
| 11 | 17.097 | 4 | 1.49782 / 82.52 | element 8, patent surface 7 |
| 12 | -127.147 | 0.1 | air | patent surface 6 |
| 13 | 8.965 | 4 | 1.49782 / 82.52 | element 9, patent surface 5 |
| 14 | 16.881 | 0.25 | air | patent surface 4 |
| 15 | 5.724 | 6 | 1.76684 / 46.8 | element 10, patent surface 3 |
| 16 | 1.031 | 0.65 | 1.5168 / 64.1 | element 11, patent surface 2 |
| 17 | infinity | 0.1713 | 1.51536 / 41.36 | patent surface 1, immersion oil |
| 18 | infinity | 0.17 | 1.523 / 58.7 | cover glass, index assumed, to the specimen |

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
