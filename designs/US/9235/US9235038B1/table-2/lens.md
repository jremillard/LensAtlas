# Microscope tube lens, 3 elements, 180 mm

- lens: US9235038B1/table-2
- source: US9235038B1
- example: Table 2
- type: microscope tube lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope tube lens from the patent "Tube lens with long front tube length within optical system
for digital pathology". It has 3 elements with spherical surfaces only. The focal length is 180 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not read here. Use surface 1. No expected value depends on it.
- Aperture: not read from the patent. No expected value depends on it. Use F/20 for drawings.
- Field: not read here.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 232.51 | air |  |
| 2 | 188.19 | 14.7 | 1.434 / 95 | element 1, CAF2 |
| 3 | -188.19 | 3.24 | air |  |
| 4 | 148.45 | 16 | 1.434 / 95 | element 2, CAF2 |
| 5 | -148.45 | 6.6 | 1.638 / 42.41 | element 3, N-KZFS11 |
| 6 | 903.6 | 153.63 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | line after Table 2, EFL |
| bf | paraxial focus from the last surface of the table |  | 153.63 | mm | 0.615 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
