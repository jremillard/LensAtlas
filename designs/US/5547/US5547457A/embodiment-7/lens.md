# Endoscope objective, 7 elements, 1 mm

- lens: US5547457A/embodiment-7
- source: US5547457A
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 15.05
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 7 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 15.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 28.9013 from surface 1.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 15.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.883 / 40.78 | element 1 |
| 2 | -4.931 | 0.1143 | air |  |
| 3 | 1.6052 | 0.2685 | 1.72 / 43.7 | element 2 |
| 4 | -3.5196 | 0.1214 | 1.51633 / 64.15 | element 3 |
| 5 | 1.1709 | 0.1429 | air |  |
| 6 | -1.4803 | 0.2857 | 1.51633 / 64.15 | element 4 |
| 7 | infinity | 0.0171 | air |  |
| 8 | infinity | 0.1829 | air | stop |
| 9 | infinity | 0.2457 | 1.883 / 40.78 | element 5 |
| 10 | -1.4469 | 0.1143 | air |  |
| 11 | 1.2177 | 0.4571 | 1.60311 / 60.7 | element 6 |
| 12 | -0.632 | 0.1714 | 1.84666 / 23.78 | element 7 |
| 13 | -1.0526 | 0.2057 | air |  |
| 14 | infinity | 0.3429 | 1.51633 / 64.15 |  |
| 15 | infinity | 0.01 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial image of the object from the last surface of the table |  | 0.01 | mm | 0.001 | printed | text.md, fB |
| ih | image height of the chief ray, magnitude | 15.05 deg | 0.2657 | mm | 0.002 | printed | text.md, image height |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
