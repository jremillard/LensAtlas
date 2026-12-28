# Microscope eyepiece, 6 elements, 39.65 mm

- lens: US3788732A/table-2
- source: US3788732A
- example: Table 2
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.65
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope eyepiece by American Optical Corporation from the patent "Four component microscope
eyepiece". It has 6 elements with spherical surfaces only. The focal length is 39.65 mm. The printed
magnification is 6.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the eye and is focused in the front focal plane of the eyepiece. The
  patent lists the surfaces from the other side, so the order is turned round here and all radii
  have the other sign. The remarks have the surface numbers of the patent's order, counted from 1.

## System

- Object at infinity.
- Stop: not read here. Use surface 1. No expected value depends on it.
- Aperture: not read from the patent. No expected value depends on it. Use F/20 for drawings.
- Field: not read here.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -86.4 | 4 | 1.6014 / 38.23 | element 1, patent surface 10 |
| 2 | 25.03 | 10.107 | 1.7335 / 51.65 | element 2, patent surface 9 |
| 3 | -25.03 | 0.2 | air | patent surface 8 |
| 4 | 25.03 | 10.107 | 1.7335 / 51.65 | element 3, patent surface 7 |
| 5 | -25.03 | 4 | 1.6014 / 38.23 | element 4, patent surface 6 |
| 6 | 86.4 | 3.074 | air | patent surface 5 |
| 7 | -17 | 1.5 | 1.74077 / 27.6 | element 5, patent surface 4 |
| 8 | 28.715 | 15.342 | air | patent surface 3 |
| 9 | -330.03 | 8 | 1.6968 / 56.15 | element 6, patent surface 2 |
| 10 | -26.47 | -15.918 | air | patent surface 1, to the focal plane |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.65 | mm | 0.159 | printed | table or the text next to it |

## Printed but not compared

- Magnification 6.3: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
