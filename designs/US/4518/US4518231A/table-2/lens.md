# Stereo microscope objective, 4 elements, 100 mm

- lens: US4518231A/table-2
- source: US4518231A
- example: Table 2
- type: stereo microscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A stereo microscope objective by Carl-Zeiss-Stiftung from the patent "Stereomicroscope". It has 4
elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: not read here. Use surface 1. No expected value depends on it.
- Aperture: not read from the patent. No expected value depends on it. Use F/20 for drawings.
- Field: not read here.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.5 | 15 | 1.61772 / 49.77 | element 1 |
| 2 | -38.1 | 0.2 | air |  |
| 3 | 538.6 | 6.7 | 1.58913 / 61.27 | element 2 |
| 4 | -109 | 0.2 | air |  |
| 5 | 124.1 | 9.7 | 1.58599 / 61.04 | element 3 |
| 6 | -84.7 | 4 | 1.7618 / 26.95 | element 4 |
| 7 | infinity | 108.7 | air | to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.51 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 108.7 | mm | 0.435 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
