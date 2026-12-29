# Microscope tube lens, 5 elements, 179.94 mm

- lens: US9235038B1/table-4
- source: US9235038B1
- example: Table 4
- type: microscope tube lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 179.94
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope tube lens from the patent "Tube lens with long front tube length within optical system
for digital pathology". It has 5 elements with spherical surfaces only. The focal length is 179.94
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 12.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 232.51 | air |  |
| 2 | 189.63 | 14.7 | 1.434 / 95 | element 1, CAF2 |
| 3 | -189.63 | 2.92 | air |  |
| 4 | 132.04 | 16 | 1.434 / 95 | element 2, CAF2 |
| 5 | -132.04 | 6.6 | 1.638 / 42.41 | element 3, N-KZFS11 |
| 6 | 925.95 | 119.07 | air |  |
| 7 | 71.77 | 10 | 1.699 / 30.2 | element 4, N-SF15 |
| 8 | infinity | 3 | 1.654 / 39.7 | element 5, N-KZFS5 |
| 9 | 39.82 | 20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 179.94 | mm | 0.72 | printed | line after Table 4, EFL |
| bf | paraxial focus from the last surface of the table |  | 20 | mm | 0.51 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Stop: it is the lens stop of the objective.
- Field: the patent prints a diagonal of 25 for the image sensor.
