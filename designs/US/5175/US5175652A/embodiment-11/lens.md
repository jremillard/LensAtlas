# Tube lens with three single lenses, design 11, flat field

- lens: US5175652A/embodiment-11
- source: US5175652A
- example: embodiment 11, in text.md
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
- Field: image heights up to 16.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.495 | 1.5 | 1.72342 / 37.88 |  |
| 2 | 18.957 | 2.85 | air |  |
| 3 | -285.7 | 1 | 1.6727 / 32.17 |  |
| 4 | 14.443 | 4 | air |  |
| 5 | 36.8 | 1.5 | 1.74443 / 49.52 |  |
| 6 | -60.786 | 96.34863 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives a range for the entrance pupil, -0.15 f~0.15 f, counted from the first surface.
  It is the back of the objective, and the lens works for this whole range.
- The table was read by an AI from the text of the patent and traced before it was taken.
