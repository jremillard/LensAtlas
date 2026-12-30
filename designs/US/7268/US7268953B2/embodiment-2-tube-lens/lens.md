# Microscope tube lens, one lens and a prism block, 164 mm

- lens: US7268953B2/embodiment-2-tube-lens
- source: US7268953B2
- example: Tube lens of embodiment 2, in text.md
- type: microscope tube lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 164.55
- wavelength_um: 0.54607
- reading: AI

## Description

A tube lens by Carl Zeiss Microimaging GmbH: a single lens and a block of glass that stands for the
prisms of the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.07 nm), and the Abbe number is the one of the e line.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 12.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.49 | 6 | 1.58565 / 46.2 |  |
| 2 | -273.84 | 14 | air |  |
| 3 | infinity | 161.2 | 1.51872 / 64.0 |  |
| 4 | infinity | 41.93 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 41.93 | mm | 0.15 | printed | tube lens of embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is calculated from the table; the patent does not print it.
- It stands 96.378 behind the objective of embodiment 2.
- The second element is a plane block of glass, the light path in the prisms.
- The table was read by an AI from the text of the patent and traced before it was taken.
