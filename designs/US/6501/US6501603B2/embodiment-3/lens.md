# Microscope objective, 17 elements, 9.006 mm, NA 0.94

- lens: US6501603B2/embodiment-3
- source: US6501603B2
- example: Embodiment 3
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.006
- numerical_aperture: 0.94
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective lens". It
has 17 elements with spherical surfaces only. The focal length is 9.006 mm, the numerical aperture
on the side of the specimen 0.94. The printed magnification is 20. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 16.931.
- Field: image heights up to 0.55.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.3982 | 5.15 | 1.61293 / 36.99 | element 1, patent surface 27 |
| 2 | -95.8203 | 1.75 | 1.51633 / 64.14 | element 2, patent surface 26 |
| 3 | 8.4093 | 5.65 | air | patent surface 25 |
| 4 | -8.8733 | 1.65 | 1.52944 / 51.72 | element 3, patent surface 24 |
| 5 | 25.6275 | 7.05 | 1.43875 / 94.99 | element 4, patent surface 23 |
| 6 | -10.9414 | 0.12 | air | patent surface 22 |
| 7 | 11.8757 | 3.3649 | 1.497 / 81.08 | element 5, patent surface 21 |
| 8 | 26.305 | 0.25 | air | patent surface 20 |
| 9 | 11.5665 | 6.3698 | 1.43875 / 94.99 | element 6, patent surface 19 |
| 10 | -18.1665 | 1.5 | 1.6134 / 43.84 | element 7, patent surface 18 |
| 11 | 6.9886 | 6.1162 | air | patent surface 17 |
| 12 | -6.2707 | 1.5024 | 1.59551 / 39.21 | element 8, patent surface 16 |
| 13 | -26.5356 | 4.7695 | 1.43875 / 94.99 | element 9, patent surface 15 |
| 14 | -10.8233 | 0.2 | air | patent surface 14 |
| 15 | -30.1344 | 4.8264 | 1.43875 / 94.99 | element 10, patent surface 13 |
| 16 | -12.1419 | 0.12 | air | patent surface 12 |
| 17 | 25.4913 | 6.5 | 1.43875 / 94.99 | element 11, patent surface 11 |
| 18 | -17.0397 | 1.95 | 1.755 / 52.32 | element 12, patent surface 10 |
| 19 | -223.7456 | 0.12 | air | patent surface 9 |
| 20 | 25.3665 | 1.95 | 1.52944 / 51.72 | element 13, patent surface 8 |
| 21 | 11.9889 | 6.48 | 1.497 / 81.08 | element 14, patent surface 7 |
| 22 | -56.1096 | 0.12 | air | patent surface 6 |
| 23 | 10.9323 | 3.15 | 1.497 / 81.08 | element 15, patent surface 5 |
| 24 | 25.5003 | 0.2 | air | patent surface 4 |
| 25 | 6.5059 | 5.7597 | 1.755 / 52.32 | element 16, patent surface 3 |
| 26 | 2.406 | 1.61 | 1.45853 / 67.94 | element 17, patent surface 2 |
| 27 | infinity | 2.04 | 1.333 / 55.79 | patent surface 1, water, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.006 | mm | 0.036 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.04 | mm | 0.00816 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.94 gives an RMS wavefront error of 0.016
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 11, at a magnification of 20,
  and the light is traced backwards here.
