# Tube lens with three single lenses, design 12, flat field

- lens: US5175652A/embodiment-12
- source: US5175652A
- example: embodiment 12, in text.md
- type: microscope tube lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

The tube lens (second objective lens) of a microscope with infinity optics, by Nikon. It takes the
parallel light from the objective and makes the first image. It is short and has a flat field with
only three single lenses. The lengths are for a focal length of 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 11.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.79 | 1.4 | 1.72342 / 37.88 |  |
| 2 | 22.66 | 1.2 | air |  |
| 3 | 93.24 | 0.9 | 1.6727 / 32.17 |  |
| 4 | 21.2 | 1.5 | air |  |
| 5 | 39.6 | 2 | 1.7481 / 52.28 |  |
| 6 | -141.53 | 96.14031 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
