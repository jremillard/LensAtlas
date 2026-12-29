# Microscope objective, 15 elements, 4.4999 mm, NA 1.4

- lens: US11086116B2/objective-2
- source: US11086116B2
- example: Objective 2
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4999
- numerical_aperture: 1.4
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Microscope objective". It has 15
elements with spherical surfaces only. The focal length is 4.4999 mm, the numerical aperture on the
side of the specimen 1.4. The printed magnification is 39.99. It is an immersion objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 12.6.
- Field: image heights up to 0.3313.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.7165 | 1.9211 | 1.8629 / 24.8 | element 1, patent surface 26 |
| 2 | 12.4297 | 0.1543 | air | patent surface 25 |
| 3 | 9.4625 | 2.4163 | 2.01169 / 28.27 | element 2, patent surface 24 |
| 4 | 11.8178 | 1.428 | air | patent surface 23 |
| 5 | 14.9856 | 1.6889 | 1.92336 / 31.6 | element 3, patent surface 22 |
| 6 | 4.7006 | 4.4902 | air | patent surface 21 |
| 7 | -4.5329 | 0.9597 | 1.64132 / 42.41 | element 4, patent surface 20 |
| 8 | 63.0583 | 4.834 | 1.57098 / 71.3 | element 5, patent surface 19 |
| 9 | -7.07 | 0.1 | air | patent surface 18 |
| 10 | 26.8537 | 5.1722 | 1.43986 / 94.66 | element 6, patent surface 17 |
| 11 | -8.7011 | 0.5499 | 1.64132 / 42.41 | element 7, patent surface 16 |
| 12 | 25.747 | 3.3108 | 1.43986 / 94.66 | element 8, patent surface 15 |
| 13 | -20.849 | 0.2 | air | patent surface 14 |
| 14 | 14.5521 | 4.8864 | 1.57098 / 71.3 | element 9, patent surface 13 |
| 15 | -36.3121 | 0.55 | 1.67717 / 38.26 | element 10, patent surface 12 |
| 16 | 10.6868 | 5.8926 | 1.43986 / 94.66 | element 11, patent surface 11 |
| 17 | -28.3662 | 0.1291 | air | patent surface 10 |
| 18 | 14.0215 | 3.3954 | 1.57098 / 71.3 | element 12, patent surface 9 |
| 19 | -148.2292 | 0.125 | air | patent surface 8 |
| 20 | 5.1311 | 3.0356 | 1.83945 / 42.74 | element 13, patent surface 7 |
| 21 | 5.3154 | 0.125 | air | patent surface 6 |
| 22 | 4.4542 | 3.4899 | 2.01169 / 28.27 | element 14, patent surface 5 |
| 23 | 1.5569 | 0.4 | 1.52458 / 59.84 | element 15, patent surface 4 |
| 24 | infinity | 0.1582 | 1.51793 / 41 | patent surface 3 |
| 25 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 2 |
| 26 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4999 | mm | 0.018 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.1582 and magnification 39.99: not a property of the lens alone, because it
  depends on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.4 gives an RMS wavefront error of 0.007
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints an image height of 13.25 and a magnification of 39.99, and the light is
  traced backwards here.
