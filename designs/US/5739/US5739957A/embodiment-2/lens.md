# Microscope objective, 11 elements, 4.5 mm, NA 1.35

- lens: US5739957A/embodiment-2
- source: US5739957A
- example: Embodiment 2
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- numerical_aperture: 1.35
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
fluorescence microscopes". It has 11 elements with spherical surfaces only. The focal length is 4.5
mm, the numerical aperture on the side of the specimen 1.35. The printed magnification is 40. It is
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 12.15.
- Field: image heights up to 0.275.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.056 | 1.56 | 1.50378 / 66.81 | element 1, patent surface 16 |
| 2 | 14.515 | 4.82 | 1.58144 / 40.75 | element 2, patent surface 15 |
| 3 | -18.693 | 11.2 | air | patent surface 14 |
| 4 | 17.072 | 1.6 | 1.6779 / 55.33 | element 3, patent surface 13 |
| 5 | 7.781 | 6.06 | 1.43389 / 95.15 | element 4, patent surface 12 |
| 6 | -15.816 | 1.49 | 1.59551 / 39.21 | element 5, patent surface 11 |
| 7 | 111.954 | 0.84 | air | patent surface 10 |
| 8 | 9.398 | 6.7 | 1.497 / 81.1 | element 6, patent surface 9 |
| 9 | -9.387 | 1.09 | 1.58144 / 40.75 | element 7, patent surface 8 |
| 10 | 7.835 | 4.1 | 1.43875 / 94.97 | element 8, patent surface 7 |
| 11 | -118.406 | 0.27 | air | patent surface 6 |
| 12 | 5.323 | 3.01 | 1.497 / 81.1 | element 9, patent surface 5 |
| 13 | 32.904 | 0.1 | air | patent surface 4 |
| 14 | 2.379 | 2.78 | 1.7865 / 50 | element 10, patent surface 3 |
| 15 | 1.437 | 0.3 | 1.50378 / 66.81 | element 11, patent surface 2 |
| 16 | infinity | 0.13 | 1.515 / 43 | patent surface 1, immersion oil, index assumed |
| 17 | infinity | 0.17 | 1.523 / 58.7 | cover glass, assumed, see Notes, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.13 and magnification 40: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has no cover glass. It is added here, 0.17 mm thick with an index of 1.523, because only
  with it the focus is at the printed working distance. No expected value depends on it.
- The patent does not give the index of the immersion oil. The value here is a usual one. No
  expected value depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.35 gives an RMS wavefront error of 0.048
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 11, at a magnification of 40,
  and the light is traced backwards here.
