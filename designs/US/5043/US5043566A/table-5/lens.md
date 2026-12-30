# Laser scanning lens, 3 elements, 179.99 mm

- lens: US5043566A/table-5
- source: US5043566A
- example: Table 5, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 179.99
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.86
- reading: program

## Description

A laser scanning lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Monitor mechanism for
use with a scanning optical apparatus with composite drawing a monitoring beams". It has 3 elements
with spherical surfaces only. The focal length is 179.99 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.86 um.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.5 | 5.74 | 1.80593 | element 1 |
| 2 | infinity | 70.14 | air |  |
| 3 | -40.35 | 5.52 | 1.80593 | element 2 |
| 4 | 67.5 | 82.41 | air |  |
| 5 | 117 | 5.15 | 1.80593 | element 3 |
| 6 | -117 | 116.620911 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 179.99 | mm | 0.72 | printed | lens table of Table 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 116.62 | mm | 0.1 | printed | text below table 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This lens stands in front of the turning mirror and focuses the beam near a modulator: 54.67 to
  the modulator and 61.95 from there to the focus, together 116.62.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
