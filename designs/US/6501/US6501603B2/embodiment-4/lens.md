# Microscope objective, 17 elements, 9.005 mm, NA 0.94

- lens: US6501603B2/embodiment-4
- source: US6501603B2
- example: Embodiment 4
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.005
- numerical_aperture: 0.94
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective lens". It
has 17 elements with spherical surfaces only. The focal length is 9.005 mm, the numerical aperture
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 16.929.
- Field: image heights up to 0.55.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.2264 | 3.6452 | 1.62004 / 36.27 | element 1, patent surface 26 |
| 2 | 57.328 | 2.7692 | 1.51633 / 64.14 | element 2, patent surface 25 |
| 3 | 8.7467 | 5.5 | air | patent surface 24 |
| 4 | -9.6596 | 1.5 | 1.52944 / 51.72 | element 3, patent surface 23 |
| 5 | 31.5209 | 6.5186 | 1.43875 / 94.99 | element 4, patent surface 22 |
| 6 | -11.4024 | 0.15 | air | patent surface 21 |
| 7 | 12.9282 | 3 | 1.497 / 81.14 | element 5, patent surface 20 |
| 8 | 26.396 | 0.2 | air | patent surface 19 |
| 9 | 9.8547 | 4.8455 | 1.43875 / 94.99 | element 6, patent surface 18 |
| 10 | -96.0772 | 1.5 | 1.52944 / 51.72 | element 7, patent surface 17 |
| 11 | 6.6718 | 6.5 | air | patent surface 16 |
| 12 | -6.3851 | 1.5 | 1.6134 / 43.84 | element 8, patent surface 15 |
| 13 | infinity | 8.0809 | 1.497 / 81.14 | element 9, patent surface 14 |
| 14 | -10.3689 | 0.15 | air | patent surface 13 |
| 15 | 45.0735 | 1.9 | 1.52944 / 51.72 | element 10, patent surface 12 |
| 16 | 13.0402 | 8.8687 | 1.43875 / 94.99 | element 11, patent surface 11 |
| 17 | -13.6959 | 1.9 | 1.52944 / 51.72 | element 12, patent surface 10 |
| 18 | -51.9571 | 0.15 | air | patent surface 9 |
| 19 | 18.5578 | 7 | 1.43875 / 94.99 | element 13, patent surface 8 |
| 20 | -16.3243 | 1.9 | 1.52944 / 51.72 | element 14, patent surface 7 |
| 21 | -45.4018 | 0.15 | air | patent surface 6 |
| 22 | 11.0264 | 3 | 1.497 / 81.14 | element 15, patent surface 5 |
| 23 | 27.7022 | 0.15 | air | patent surface 4 |
| 24 | 6.4851 | 5.6698 | 1.755 / 52.32 | element 16, patent surface 3 |
| 25 | 2.339 | 1.65 | 1.45853 / 67.94 | element 17, patent surface 2 |
| 26 | infinity | 2.05 | 1.333 / 55.79 | patent surface 1, water, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.005 | mm | 0.036 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.05 | mm | 0.0082 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.94 gives an RMS wavefront error of 0.015
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 11, at a magnification of 20,
  and the light is traced backwards here.
