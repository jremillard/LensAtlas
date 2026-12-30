# Endoscope objective, 6 elements, 1 mm

- lens: US5547457A/embodiment-6-short-distance
- source: US5547457A
- example: Embodiment 6, short object distance, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 46.22
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 6 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 46.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 8.3464 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 46.217 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3797 | 1.883 / 40.78 | element 1 |
| 2 | 2.2152 | 3.3102 | air |  |
| 3 | 2.2785 | 0.4747 | 1.51633 / 64.15 | element 2 |
| 4 | infinity | 0.019 | air |  |
| 5 | infinity | 0.4304 | air | stop |
| 6 | infinity | 0.3797 | 1.883 / 40.78 | element 3 |
| 7 | 11.1652 | 0.5506 | air |  |
| 8 | infinity | 0.2532 | 1.51633 / 64.15 |  |
| 9 | infinity | 0.1266 | air |  |
| 10 | infinity | 0.6646 | 1.51633 / 64.15 | element 4 |
| 11 | -2.6582 | 0.2215 | air |  |
| 12 | 2.2266 | 1.5823 | 1.72916 / 54.68 | element 5 |
| 13 | -1.943 | 0.3291 | 1.84666 / 23.78 | element 6 |
| 14 | 25.9835 | 0.5443 | air |  |
| 15 | infinity | 0.7848 | 1.51633 / 64.15 |  |
| 16 | infinity | 0.016 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 6, short object distance in text.md |
| bf | paraxial image of the object from the last surface of the table |  | 0.016 | mm | 0.001 | printed | text.md, fB |
| ih | image height of the chief ray, magnitude | 46.217 deg | 0.7184 | mm | 0.002 | printed | text.md, image height |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
