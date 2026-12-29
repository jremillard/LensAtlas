# Stereo microscope objective, 8 elements, 50 mm

- lens: US7561339B2/embodiment-1
- source: US7561339B2
- example: Embodiment 1
- type: stereo microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- wavelength_um: 0.5461
- reading: AI

## Description

A stereo microscope objective by Carl Zeiss MicroImaging GmbH from the patent "Objective for
stereomicroscopes". It has 8 elements with spherical surfaces only. The focal length is 50 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent's order, counted
  from 1.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 47.
- Half field: 10.2 degrees at the weakest magnification.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.2423 | 5.8 | 1.65803 / 39.4 | element 1, patent surface 13 |
| 2 | 258.513 | 8.9 | 1.791789 / 25.89 | element 2, patent surface 12 |
| 3 | -95.0314 | 0.92221 | air | patent surface 11 |
| 4 | 294.273 | 11.5 | 1.49845 / 81.13 | element 3, patent surface 10 |
| 5 | -73.9179 | 0.15 | air | patent surface 9 |
| 6 | 386.817 | 6.6 | 1.61664 / 44.27 | element 4, patent surface 8 |
| 7 | 51.9582 | 17.9 | 1.49845 / 81.13 | element 5, patent surface 7 |
| 8 | -131.4635 | 0.15 | air | patent surface 6 |
| 9 | 81.166 | 17.25 | 1.49845 / 81.13 | element 6, patent surface 5 |
| 10 | -69.2826 | 7.5 | 1.677629 / 32 | element 7, patent surface 4 |
| 11 | 515.789 | 10.5 | air | patent surface 3 |
| 12 | 39.2423 | 13.1 | 1.53019 / 76.58 | element 8, patent surface 2 |
| 13 | 334.943 | 31.99693 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.51 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 31.99693 | mm | 0.128 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Aperture: it is the exit pupil of the objective and covers the beams for both eyes.
- Field: the patent prints a tangent of 0.18.
