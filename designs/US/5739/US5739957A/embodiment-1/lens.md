# Microscope objective, 11 elements, 1.8 mm, NA 1.4

- lens: US5739957A/embodiment-1
- source: US5739957A
- example: Embodiment 1
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- numerical_aperture: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
fluorescence microscopes". It has 11 elements with spherical surfaces only. The focal length is 1.8
mm, the numerical aperture on the side of the specimen 1.4. The printed magnification is 100. It is
an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.04.
- Field: image heights up to 0.11.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.7597 | 1.98 | 1.50378 / 66.81 | element 1, patent surface 16 |
| 2 | 6.3963 | 3.55 | 1.58144 / 40.75 | element 2, patent surface 15 |
| 3 | -14.433 | 17.79 | air | patent surface 14 |
| 4 | -62.495 | 1.19 | 1.6779 / 55.33 | element 3, patent surface 13 |
| 5 | 5.017 | 4.8 | 1.43389 / 95.15 | element 4, patent surface 12 |
| 6 | -4.993 | 1.31 | 1.58144 / 40.75 | element 5, patent surface 11 |
| 7 | -9.6 | 0.3 | air | patent surface 10 |
| 8 | 6.824 | 4.94 | 1.43389 / 95.15 | element 6, patent surface 9 |
| 9 | -6.124 | 1.19 | 1.53172 / 48.9 | element 7, patent surface 8 |
| 10 | 4.675 | 3.67 | 1.43389 / 95.15 | element 8, patent surface 7 |
| 11 | -12.019 | 0.19 | air | patent surface 6 |
| 12 | 3.964 | 2.6 | 1.497 / 81.1 | element 9, patent surface 5 |
| 13 | 30.686 | 0.15 | air | patent surface 4 |
| 14 | 1.564 | 1.55 | 1.7865 / 50 | element 10, patent surface 3 |
| 15 | 1.086 | 0.41 | 1.51633 / 64.15 | element 11, patent surface 2 |
| 16 | infinity | 0.14 | 1.515 / 43 | patent surface 1, immersion oil, index assumed |
| 17 | infinity | 0.17 | 1.523 / 58.7 | cover glass, assumed, see Notes, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.14 and magnification 100: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has no cover glass. It is added here, 0.17 mm thick with an index of 1.523, because only
  with it the focus is at the printed working distance. No expected value depends on it.
- The patent does not give the index of the immersion oil. The value here is a usual one. No
  expected value depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.4 gives an RMS wavefront error of 0.051
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 11, at a magnification of
  100, and the light is traced backwards here.
