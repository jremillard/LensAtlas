# Microscope objective, 13 elements, 1.33 mm, NA 0.95

- lens: US5636058A/embodiment-1
- source: US5636058A
- example: Embodiment 1
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.33
- numerical_aperture: 0.95
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Microscope objective lens and
microscope using the same". It has 13 elements with spherical surfaces only. The focal length is
1.33 mm, the numerical aperture on the side of the specimen 0.95. The printed magnification is 150.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 2.527.
- Field: image heights up to 0.06.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.19 | 2 | 1.7481 / 52.3 | element 1, patent surface 21 |
| 2 | -3.26 | 1 | 1.58913 / 61.1 | element 2, patent surface 20 |
| 3 | 4.25 | 7 | air | patent surface 19 |
| 4 | -146.43 | 3.4 | 1.67025 / 57.5 | element 3, patent surface 18 |
| 5 | 5.25 | 3 | 1.78472 / 25.8 | element 4, patent surface 17 |
| 6 | -874.78 | 0.5 | air | patent surface 16 |
| 7 | 164.01 | 4.5 | 1.49782 / 82.5 | element 5, patent surface 15 |
| 8 | -4.62 | 1.1 | 1.68893 / 31.1 | element 6, patent surface 14 |
| 9 | -16.37 | 0.1 | air | patent surface 13 |
| 10 | 17.5 | 4.8 | 1.49782 / 82.5 | element 7, patent surface 12 |
| 11 | -6.68 | 1.1 | 1.61266 / 44.4 | element 8, patent surface 11 |
| 12 | -26.72 | 0.1 | air | patent surface 10 |
| 13 | 8.06 | 5 | 1.49782 / 86.5 | element 9, patent surface 9 |
| 14 | -10.65 | 1 | 1.79504 / 28.6 | element 10, patent surface 8 |
| 15 | -704.79 | 0.1 | air | patent surface 7 |
| 16 | 9.86 | 2.3 | 1.43388 / 95.6 | element 11, patent surface 6 |
| 17 | 235.08 | 0.05 | air | patent surface 5 |
| 18 | 4.8 | 2 | 1.43388 / 95.6 | element 12, patent surface 4 |
| 19 | 6.92 | 0.05 | air | patent surface 3 |
| 20 | 2.38 | 2.49 | 1.76684 / 46.8 | element 13, patent surface 2 |
| 21 | 2.1 | 0.4 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.33 | mm | 0.00532 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.4 | mm | 0.051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 150: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.95 gives an RMS wavefront error of 0.006
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 9, at a magnification of 150,
  and the light is traced backwards here.
