# Microscope eyepiece, 6 elements, 16.126 mm

- lens: US3807835A/table-2
- source: US3807835A
- example: Table 2
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.126
- half_field_deg: 25.7
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope eyepiece by American Optical Corporation from the patent "Four component microscope
eyepiece". It has 6 elements with spherical surfaces only. The focal length is 16.126 mm. The
printed magnification is 15.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the eye and is focused in the front focal plane of the eyepiece. The
  patent lists the surfaces from the other side, so the order is turned round here and all radii
  have the other sign. The remarks have the surface numbers of the patent's order, counted from 1.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use F/20 for drawings.
- Half field: 25.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -57.67 | 1.802 | 1.78472 / 25.8 | element 1, patent surface 10 |
| 2 | 39.257 | 5.517 | 1.6209 / 60.3 | element 2, patent surface 9 |
| 3 | -18.29 | 0.5 | air | patent surface 8 |
| 4 | 147.398 | 4.941 | 1.6209 / 60.3 | element 3, patent surface 7 |
| 5 | -44.428 | 0.5 | air | patent surface 6 |
| 6 | 30.87 | 8.519 | 1.6209 / 60.3 | element 4, patent surface 5 |
| 7 | 69.122 | 41.39 | air | patent surface 4 |
| 8 | -38.3 | 2.501 | 1.78472 / 25.8 | element 5, patent surface 3 |
| 9 | -19.075 | 1.801 | 1.51742 / 52.2 | element 6, patent surface 2 |
| 10 | 214.5 | -25.72 | air | patent surface 1, to the focal plane |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.126 | mm | 0.0645 | printed | table or the text next to it |

## Printed but not compared

- Magnification 15.5: not a property of the lens alone, because it depends on the tube length or
  tube lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
- Stop: the patent only says that the exit pupil is at least one focal length behind the eyepiece.
- Field: the patent prints an apparent field of view of 51.4 degrees.
