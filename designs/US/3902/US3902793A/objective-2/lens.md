# Microscope objective, 9 elements, 1.83 mm, NA 1.25

- lens: US3902793A/objective-2
- source: US3902793A
- example: Objective 2
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.83
- numerical_aperture: 1.25
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by American Optical Corporation from the patent "Five member oil immersion
microscope objective". It has 9 elements with spherical surfaces only. The focal length is 1.83 mm,
the numerical aperture on the side of the specimen 1.25. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.575.
- Field: image heights up to 0.12.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.53 | 1.8 | 1.61328 / 44.28 | element 1, patent surface 14 |
| 2 | 6.008 | 2.1 | 1.74054 / 27.59 | element 2, patent surface 13 |
| 3 | -55.43 | 14.712 | air | patent surface 12 |
| 4 | 22.77 | 5 | 1.48651 / 84.46 | element 3, patent surface 11 |
| 5 | -5.889 | 1.2 | 1.80491 / 25.42 | element 4, patent surface 10 |
| 6 | -26.543 | 0.05 | air | patent surface 9 |
| 7 | 8.298 | 4.65 | 1.48651 / 84.46 | element 5, patent surface 8 |
| 8 | -8.298 | 1.2 | 1.80491 / 25.42 | element 6, patent surface 7 |
| 9 | -15.779 | 0.3 | air | patent surface 6 |
| 10 | 6.077 | 2 | 1.78833 / 50.47 | element 7, patent surface 5 |
| 11 | 11.255 | 0.02 | air | patent surface 4 |
| 12 | 2.856 | 2.92 | 1.96028 / 34.92 | element 8, patent surface 3 |
| 13 | 1.5 | 0.625 | 1.517 / 64.54 | element 9, patent surface 2 |
| 14 | infinity | 0.3316 | 1.515 / 43 | patent surface 1, immersion oil, index assumed, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.00732 | printed | text before the table: "the value of F is 1.830" |
| bf | paraxial focus from the last surface of the table |  | 0.3316 | mm | 0.00133 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not give the index of the immersion oil. The value here is a usual one. No
  expected value depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints an image field with the diameter 24 and a magnification of 100.
