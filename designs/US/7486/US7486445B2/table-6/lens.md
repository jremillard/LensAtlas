# Microscope objective, 15 elements, 3 mm, NA 1.4

- lens: US7486445B2/table-6
- source: US7486445B2
- example: Table 6
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- numerical_aperture: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Immersion type microscope objective".
It has 15 elements with spherical surfaces only. The focal length is 3 mm, the numerical aperture on
the side of the specimen 1.4. The printed magnification is 60. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.4.
- Field: image heights up to 0.1833.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.1656 | 5.5869 | 1.8 / 29.8 | element 1, patent surface 25 |
| 2 | 16.5008 | 2.1379 | 1.5163 / 64.2 | element 2, patent surface 24 |
| 3 | 3.3602 | 2.38 | air | patent surface 23 |
| 4 | -3.4357 | 1 | 1.61336 / 44.5 | element 3, patent surface 22 |
| 5 | 6.3221 | 6.0366 | 1.49692 / 81.5 | element 4, patent surface 21 |
| 6 | -5.7331 | 0.5564 | air | patent surface 20 |
| 7 | 111.2141 | 1 | 1.63797 / 42.4 | element 5, patent surface 19 |
| 8 | 11.7519 | 4.512 | 1.43873 / 95.2 | element 6, patent surface 18 |
| 9 | -7.0014 | 0.65 | air | patent surface 17 |
| 10 | -6.4397 | 1 | 1.63797 / 42.4 | element 7, patent surface 16 |
| 11 | 33.2401 | 2.7514 | 1.43873 / 95.2 | element 8, patent surface 15 |
| 12 | -13.5205 | 0.2 | air | patent surface 14 |
| 13 | 12.7994 | 3.7597 | 1.43873 / 95.2 | element 9, patent surface 13 |
| 14 | -30.7512 | 1 | 1.63797 / 42.4 | element 10, patent surface 12 |
| 15 | 9.5805 | 6.3021 | 1.49692 / 81.5 | element 11, patent surface 11 |
| 16 | -15.6845 | 0.1819 | air | patent surface 10 |
| 17 | 17.9821 | 1.9585 | 1.56879 / 71.4 | element 12, patent surface 9 |
| 18 | infinity | 0.0996 | air | patent surface 8 |
| 19 | 5.4383 | 4.7312 | 1.58909 / 61.1 | element 13, patent surface 7 |
| 20 | 4.8347 | 0.15 | air | patent surface 6 |
| 21 | 2.4236 | 2.4899 | 1.88298 / 40.8 | element 14, patent surface 5 |
| 22 | 1.1911 | 0.45 | 1.5163 / 64.2 | element 15, patent surface 4 |
| 23 | infinity | 0.16 | 1.51483 / 41 | patent surface 3 |
| 24 | infinity | 0.17 | 1.52426 / 54.3 | patent surface 2 |
| 25 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.16 and magnification 60: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.4 gives an RMS wavefront error of 0.001
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 22 and a magnification of 60.
