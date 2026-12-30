# Endoscope objective, 5 elements, 1.001 mm

- lens: US5547457A/embodiment-4
- source: US5547457A
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.001
- f_number: not given
- half_field_deg: 29.83
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1.001 mm, with a
half field of 29.83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 71.8422 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 29.826 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4237 | 1.883 / 40.78 | element 1 |
| 2 | 1.1197 | 0.5614 | air |  |
| 3 | 1.5074 | 0.7415 | 1.80518 / 25.43 | element 2 |
| 4 | infinity | 0.5297 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | infinity | 0.5297 | 1.51633 / 64.15 |  |
| 7 | infinity | 0.339 | air |  |
| 8 | infinity | 0.4555 | 1.883 / 40.78 | element 3 |
| 9 | -2.6822 | 0.2119 | air |  |
| 10 | 2.2574 | 0.8475 | 1.60311 / 60.7 | element 4 |
| 11 | -1.1716 | 0.3178 | 1.84666 / 23.78 | element 5 |
| 12 | -1.9513 | 0.3814 | air |  |
| 13 | infinity | 0.6356 | 1.51633 / 64.15 |  |
| 14 | infinity | 0.038 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.001 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial image of the object from the last surface of the table |  | 0.038 | mm | 0.001 | printed | text.md, fB |
| ih | image height of the chief ray, magnitude | 29.826 deg | 0.4926 | mm | 0.002 | printed | text.md, image height |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
