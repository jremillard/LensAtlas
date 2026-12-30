# Laser beam expander, 2 elements, 1.33 times

- lens: US5825555A/beam-expander-5
- source: US5825555A
- example: Beam expander, example 5 (Table 7) in text.md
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
"Beam projecting apparatus". It widens the beam of a laser level 1.33 times. The first lens moves to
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
| 1 | -68.751 | 2.5 | 1.55463 / 58.7 | element 1 |
| 2 | 121.059 | 23.37 | air |  |
| 3 | 330.562 | 3.5 | 1.57838 / 40.7 | element 2 |
| 4 | -74.023 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beam_expansion | width of the beam behind the lens divided by the width in front |  | 1.33 |  | 0.006 | printed | Table 7 and text in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Indices are for 635 nm, Abbe numbers for the d line.
- The table gives a magnification of 1.333.
- The table was read by an AI from the text of the patent and traced before it was taken.
