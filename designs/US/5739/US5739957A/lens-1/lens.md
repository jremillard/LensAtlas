# Microscope objective, 10 elements, 9 mm, NA 0.8

- lens: US5739957A/lens-1
- source: US5739957A
- example: Lens table 3 of the patent
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- numerical_aperture: 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
fluorescence microscopes". It has 10 elements with spherical surfaces only. The focal length is 9
mm, the numerical aperture on the side of the specimen 0.8. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 14.4.
- Field: image heights up to 0.55.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.826 | 1.7 | 1.48749 / 70.2 | element 1, patent surface 16 |
| 2 | 14.391 | 5 | 1.58144 / 40.75 | element 2, patent surface 15 |
| 3 | -34.346 | 4.99 | air | patent surface 14 |
| 4 | 24.249 | 1.7 | 1.59551 / 39.21 | element 3, patent surface 13 |
| 5 | 12.709 | 7 | 1.43389 / 95.15 | element 4, patent surface 12 |
| 6 | -10.768 | 1.6 | 1.6134 / 43.84 | element 5, patent surface 11 |
| 7 | 104.259 | 0.41 | air | patent surface 10 |
| 8 | 14.333 | 3.68 | 1.56907 / 71.3 | element 6, patent surface 9 |
| 9 | 70.158 | 4.21 | air | patent surface 8 |
| 10 | 8.585 | 4.5 | 1.43389 / 95.15 | element 7, patent surface 7 |
| 11 | -19.488 | 1.5 | 1.59551 / 39.21 | element 8, patent surface 6 |
| 12 | 11.135 | 2.7 | air | patent surface 5 |
| 13 | 6.142 | 2 | 1.56907 / 71.3 | element 9, patent surface 4 |
| 14 | 26.297 | 0.17 | air | patent surface 3 |
| 15 | 3.43 | 2.9 | 1.7865 / 50 | element 10, patent surface 2 |
| 16 | 2.757 | 0.83 | air | patent surface 1 |
| 17 | infinity | 0.17 | 1.523 / 58.7 | cover glass, assumed, see Notes, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.036 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.83 and magnification 20: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has no cover glass. It is added here, 0.17 mm thick with an index of 1.523, because only
  with it the focus is at the printed working distance. No expected value depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.8 gives an RMS wavefront error of 0.009
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 11, at a magnification of 20,
  and the light is traced backwards here.
