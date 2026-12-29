# Microscope tube lens with telescope, 7 elements, 359.78 mm

- lens: US9235038B1/table-3
- source: US9235038B1
- example: Table 3
- type: microscope tube lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 359.78
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope tube lens with telescope from the patent "Tube lens with long front tube length within
optical system for digital pathology". It has 7 elements with spherical surfaces only. The focal
length is 359.78 mm.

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
| 1 | infinity | 153.85 | air |  |
| 2 | 34.95 | 6.9 | 1.434 / 95 | element 1, CAF2 |
| 3 | -217.78 | 4.09 | 1.654 / 39.7 | element 2, N-KZFS5 |
| 4 | 217.78 | 48.97 | air |  |
| 5 | -23.36 | 2.96 | 1.589 / 61.27 | element 3, N-SK5 |
| 6 | 254.45 | 5.7 | 1.805 / 25.36 | element 4, N-SF6 |
| 7 | -131.01 | 10.04 | air |  |
| 8 | 188.19 | 14.7 | 1.434 / 95 | element 5, CAF2 |
| 9 | -188.19 | 8.24 | air |  |
| 10 | 148.45 | 16 | 1.434 / 95 | element 6, CAF2 |
| 11 | -148.45 | 6.6 | 1.638 / 42.41 | element 7, N-KZFS11 |
| 12 | 903.6 | 153.63 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 359.78 | mm | 1.44 | printed | line after Table 3, EFL |

## Printed but not compared

- Distance of 153.63 after the last surface: the paraxial focus is at 149.86. The patent does not
  say where its image plane is relative to the paraxial focus.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Stop: it is the lens stop of the objective.
- Field: the patent prints a diagonal of 25 for the image sensor.
