# Microscope objective, 16 elements, 1.803 mm, NA 1.486

- lens: US10884229B2/objective-4
- source: US10884229B2
- example: Objective 4
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.803
- numerical_aperture: 1.486
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Immersion microscope objective". It
has 16 elements with spherical surfaces only. The focal length is 1.803 mm, the numerical aperture
on the side of the specimen 1.486. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.3585.
- Field: image heights up to 0.12.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.6546 | 2.1476 | 1.738 / 32.33 | element 1, patent surface 26 |
| 2 | 62.1642 | 2.7471 | air | patent surface 25 |
| 3 | -25.6406 | 0.9971 | 1.63775 / 42.41 | element 2, patent surface 24 |
| 4 | 2.5957 | 1.85 | air | patent surface 23 |
| 5 | -2.5361 | 3.4091 | 1.755 / 52.32 | element 3, patent surface 22 |
| 6 | 13.8634 | 3.5551 | 1.56907 / 71.3 | element 4, patent surface 21 |
| 7 | -5.4558 | 0.3597 | air | patent surface 20 |
| 8 | -97.71 | 0.75 | 1.63775 / 42.41 | element 5, patent surface 19 |
| 9 | 26.7569 | 2.7708 | 1.43875 / 94.66 | element 6, patent surface 18 |
| 10 | -10.2057 | 0.8771 | air | patent surface 17 |
| 11 | 19.3432 | 0.75 | 1.63775 / 42.41 | element 7, patent surface 16 |
| 12 | 6.7129 | 5.4936 | 1.43875 / 94.66 | element 8, patent surface 15 |
| 13 | -8.2427 | 0.75 | 1.755 / 52.32 | element 9, patent surface 14 |
| 14 | -73.5 | 0.1894 | air | patent surface 13 |
| 15 | 10.2146 | 4.6469 | 1.43875 / 94.66 | element 10, patent surface 12 |
| 16 | -21.228 | 0.95 | 1.63775 / 42.41 | element 11, patent surface 11 |
| 17 | 8.2417 | 6.716 | 1.43875 / 94.66 | element 12, patent surface 10 |
| 18 | -14.7319 | 0.15 | air | patent surface 9 |
| 19 | 32.1203 | 2.2496 | 1.56907 / 71.3 | element 13, patent surface 8 |
| 20 | -32.1203 | 0.2097 | air | patent surface 7 |
| 21 | 8.5504 | 3.398 | 1.56907 / 71.3 | element 14, patent surface 6 |
| 22 | 37.8958 | 0.12 | air | patent surface 5 |
| 23 | 2.8995 | 3.26 | 1.755 / 52.32 | element 15, patent surface 4 |
| 24 | 2.8807 | 0.75 | 1.51823 / 58.9 | element 16, patent surface 3 |
| 25 | infinity | 0.15 | 1.51495 / 41 | patent surface 2 |
| 26 | infinity | 0.17 | 1.52397 / 54.41 | patent surface 1 |
| 27 | infinity | 0 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.803 | mm | 0.00721 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.486 gives an RMS wavefront error of
  0.013 waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints that an object height of 0.07 is 0.6 of the largest one.
