# Microscope objective, 12 elements, 8.9986 mm, NA 0.9

- lens: US11199687B2/objective-5
- source: US11199687B2
- example: Objective 5
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.9986
- numerical_aperture: 0.9
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Dry objective". It has 12 elements
with spherical surfaces only. The focal length is 8.9986 mm, the numerical aperture on the side of
the specimen 0.9. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 16.197.
- Field: image heights up to 0.66.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.6541 | 2.0155 | 1.43985 / 94.93 | element 1, patent surface 20 |
| 2 | 38.5353 | 0.2012 | air | patent surface 19 |
| 3 | 9.4344 | 3.9492 | 1.74341 / 32.26 | element 2, patent surface 18 |
| 4 | 16.574 | 0.9979 | 1.77621 / 49.6 | element 3, patent surface 17 |
| 5 | 6.6741 | 5.5547 | air | patent surface 16 |
| 6 | -8.4946 | 1.4815 | 1.64132 / 42.41 | element 4, patent surface 15 |
| 7 | 27.8 | 5.2164 | 1.49846 / 81.54 | element 5, patent surface 14 |
| 8 | -11.2126 | 0.789 | air | patent surface 13 |
| 9 | 14.461 | 6.2785 | 1.43985 / 94.93 | element 6, patent surface 12 |
| 10 | -12.4281 | 1 | 1.64132 / 42.41 | element 7, patent surface 11 |
| 11 | 15.1492 | 3.6647 | 1.43985 / 94.93 | element 8, patent surface 10 |
| 12 | -95.1016 | 0.25 | air | patent surface 9 |
| 13 | 18.4167 | 1 | 1.64132 / 42.41 | element 9, patent surface 8 |
| 14 | 8.9286 | 7.2559 | 1.57098 / 71.3 | element 10, patent surface 7 |
| 15 | -33.2321 | 0.25 | air | patent surface 6 |
| 16 | 6.7317 | 4.728 | 1.69841 / 59 | element 11, patent surface 5 |
| 17 | 8.1816 | 0.25 | air | patent surface 4 |
| 18 | 4.473 | 3.836 | 1.69841 / 59 | element 12, patent surface 3 |
| 19 | 3.2439 | 0.7 | air | patent surface 2 |
| 20 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 1 |
| 21 | infinity | 0 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.9986 | mm | 0.036 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 16 to 19 |  | 13.205 | mm | 0.106 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 9 to 15 |  | 23.094 | mm | 0.185 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 8 |  | -119.1265 | mm | 0.953 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.9 gives an RMS wavefront error of 0.007
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to this height.
