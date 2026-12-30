# Telescope objective, 4 elements, 152.2 mm

- lens: US11747601B2/embodiment-1
- source: US11747601B2
- example: Embodiment 1, in text.md
- type: telescope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 152.2
- f_number: not given
- half_field_deg: 3.54
- wavelength_um: 0.5876
- reading: program

## Description

A telescope objective by ASIA OPTICAL CO., INC. from the patent "Telescope and telescope series". It
has 4 elements with spherical surfaces only. The focal length is 152.2 mm, with a half field of 3.54
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 3.54 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 169.65 | 2.37 | 1.6727 / 32.19 | element 1 |
| 2 | 86.5 | 8.07 | 1.497 / 81.64 | element 2 |
| 3 | -567.24 | 0.47 | air |  |
| 4 | 94.93 | 6.01 | 1.5168 / 64.13 | element 3 |
| 5 | 191.69 | 146.15 | air |  |
| 6 | 31.7 | 4 | 1.5168 / 64.13 | element 4 |
| 7 | 48.96 | 17.05 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 152.2 | mm | 0.609 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent calls the focal length used here "fo".
- This is the front of a telescope of 3 to 18 times: the objective and the field lens before the
  first image plane. The erecting lenses and the eyepiece are not listed. The half field is that of
  3 times. The printed effective diameter of surface 1 is 50 mm.
