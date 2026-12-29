# Microscope objective, 13 elements, 4.5 mm, NA 1

- lens: US5502596A/example-2
- source: US5502596A
- example: Example 2
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- numerical_aperture: 1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Immersion microscope
objective". It has 13 elements with spherical surfaces only. The focal length is 4.5 mm, the
numerical aperture on the side of the specimen 1. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.
- Field: image heights up to 0.25.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.548 | 4.0001 | 1.7865 / 50 | element 1, patent surface 20 |
| 2 | -15.8403 | 1.0011 | 1.50847 / 60.83 | element 2, patent surface 19 |
| 3 | 5.6613 | 5.5936 | air | patent surface 18 |
| 4 | -3.8298 | 2.82 | 1.50847 / 60.83 | element 3, patent surface 17 |
| 5 | 14.358 | 7.7481 | 1.43875 / 94.97 | element 4, patent surface 16 |
| 6 | -7.8936 | 0.4 | air | patent surface 15 |
| 7 | 36.723 | 1 | 1.51633 / 64.15 | element 5, patent surface 14 |
| 8 | 11.4926 | 5.5 | 1.43875 / 94.97 | element 6, patent surface 13 |
| 9 | -15.1902 | 0.2 | air | patent surface 12 |
| 10 | 34.3387 | 1 | 1.52944 / 51.72 | element 7, patent surface 11 |
| 11 | 9.5103 | 6.8 | 1.43875 / 94.97 | element 8, patent surface 10 |
| 12 | -7.8375 | 1 | 1.6134 / 43.84 | element 9, patent surface 9 |
| 13 | 427.9076 | 0.201 | air | patent surface 8 |
| 14 | 8.9533 | 2.8 | 1.497 / 81.1 | element 10, patent surface 7 |
| 15 | 174.4681 | 0.2 | air | patent surface 6 |
| 16 | 5.3748 | 2.6 | 1.56907 / 71.3 | element 11, patent surface 5 |
| 17 | 11.564 | 0.2 | air | patent surface 4 |
| 18 | 4.2001 | 3.2 | 1.7865 / 50 | element 12, patent surface 3 |
| 19 | 1.079 | 0.7 | 1.51633 / 64.15 | element 13, patent surface 2 |
| 20 | infinity | 0.16 | 1.51548 / 43.1 | patent surface 1, immersion oil |
| 21 | infinity | 0.17 | 1.523 / 58.7 | cover glass, assumed, see Notes, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | text: "In each Example, the focal length f is 4.5" |

## Printed but not compared

- Working distance 0.16: not a property of the lens alone, because it depends on the tube length or
  tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has no cover glass. It is added here, 0.17 mm thick with an index of 1.523, because only
  with it the focus is at the printed working distance. No expected value depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 10, at a magnification of 40,
  and the light is traced backwards here.
