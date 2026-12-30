# Endoscope objective, 5 elements, 1 mm, f/3

- lens: US4674844A/embodiment-8
- source: US4674844A
- example: Embodiment 8 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3
- half_field_deg: 59.5
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endscope". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/3, with a
half field of 59.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.6673 | 0.3333 | 1.883 / 40.78 | element 1 |
| 2 | 0.864 | 0.5867 | air |  |
| 3 | infinity | 0.6667 | 1.53172 / 48.9 | plane plate |
| 4 | infinity | 0.5333 | air |  |
| 5 | 2.6013 | 0.9533 | 1.741 / 52.68 | element 2 |
| 6 | -2.6013 | 0.0667 | air |  |
| 7 | infinity | 0.0667 | air | stop |
| 8 | 1.7973 | 0.7 | 1.51633 / 64.15 | element 3 |
| 9 | -0.964 | 0.3333 | 1.80518 / 25.43 | element 4 |
| 10 | -1.558 | 0.4667 | air |  |
| 11 | -0.8967 | 0.3333 | 1.76182 / 26.55 | element 5 |
| 12 | -1.7693 | 0.42 | air |  |
| 13 | infinity | 0.6667 | 1.51633 / 64.15 | plane plate |
| 14 | infinity | -0.05455105 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed image height is 1.062 at the edge of the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
