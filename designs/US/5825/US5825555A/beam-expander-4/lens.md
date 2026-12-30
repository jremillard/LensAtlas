# Laser beam expander, 2 elements, 1.7 times

- lens: US5825555A/beam-expander-4
- source: US5825555A
- example: Beam expander, example 4 (Table 6) in text.md
- type: laser beam expander
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.635
- reading: AI

## Description

A laser beam expander of two single lenses by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent
"Beam projecting apparatus". It widens the beam of a laser level 1.7 times. The first lens moves to
shift the waist of the beam.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 635 nm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.796 | 2.5 | 1.79857 / 25.4 | element 1 |
| 2 | 29.16 | 36.79 | air |  |
| 3 | -122.664 | 3.8 | 1.45488 / 90.3 | element 2 |
| 4 | -32.265 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beam_expansion | width of the beam behind the lens divided by the width in front |  | 1.7 |  | 0.02 | printed | Table 6 and text in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Indices are for 635 nm, Abbe numbers for the d line.
- The patent prints D2 = 39.79. With it the light leaves the expander not parallel, and the
  magnification is 1.77. With 36.79, one digit changed, the light leaves parallel to seven decimals,
  as in the four other examples, and the magnification is 1.715.
- The table gives a magnification of 1.715.
- The table was read by an AI from the text of the patent and traced before it was taken.
