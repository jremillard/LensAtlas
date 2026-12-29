# Microscope objective, 15 elements, 4.4999 mm, NA 1.4

- lens: US11086116B2/table-1
- source: US11086116B2
- example: Table 1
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
| 1 | 9.2174 | 1.8859 | 1.8629 / 24.8 | element 1, patent surface 26 |
| 2 | 13.3247 | 0.1517 | air | patent surface 25 |
| 3 | 8.4408 | 1.6421 | 1.68082 / 55.34 | element 2, patent surface 24 |
| 4 | 11.6567 | 0.5799 | air | patent surface 23 |
| 5 | 11.7911 | 2.3279 | 1.88815 / 40.76 | element 3, patent surface 22 |
| 6 | 4.3629 | 4.9408 | air | patent surface 21 |
| 7 | -4.6287 | 1.1537 | 1.64132 / 42.41 | element 4, patent surface 20 |
| 8 | 20.2873 | 5.279 | 1.57098 / 71.3 | element 5, patent surface 19 |
| 9 | -7.3026 | 0.1 | air | patent surface 18 |
| 10 | 55.4175 | 4.1 | 1.43986 / 94.66 | element 6, patent surface 17 |
| 11 | -8.7006 | 0.55 | 1.64132 / 42.41 | element 7, patent surface 16 |
| 12 | 19.1693 | 3.9396 | 1.43986 / 94.66 | element 8, patent surface 15 |
| 13 | -18.3595 | 0.2 | air | patent surface 14 |
| 14 | 15.1549 | 5.0748 | 1.57098 / 71.3 | element 9, patent surface 13 |
| 15 | -30.2053 | 0.55 | 1.67717 / 38.26 | element 10, patent surface 12 |
| 16 | 11.4164 | 6.488 | 1.43986 / 94.66 | element 11, patent surface 11 |
| 17 | -21.9126 | 0.125 | air | patent surface 10 |
| 18 | 12.5464 | 3.7417 | 1.57098 / 71.3 | element 12, patent surface 9 |
| 19 | infinity | 0.125 | air | patent surface 8 |
| 20 | 4.8951 | 3.0053 | 1.88815 / 40.76 | element 13, patent surface 7 |
| 21 | 5.6526 | 0.125 | air | patent surface 6 |
| 22 | 3.8939 | 2.5917 | 1.88815 / 40.76 | element 14, patent surface 5 |
| 23 | 1.02 | 0.6 | 1.51825 / 64.14 | element 15, patent surface 4 |
| 24 | infinity | 0.1349 | 1.51793 / 41 | patent surface 3 |
| 25 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 2 |
| 26 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4999 | mm | 0.018 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.1349 and magnification 39.99: not a property of the lens alone, because it
  depends on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.4 gives an RMS wavefront error of 0.007
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints an image height of 13.25 and a magnification of 39.99, and the light is
  traced backwards here.
