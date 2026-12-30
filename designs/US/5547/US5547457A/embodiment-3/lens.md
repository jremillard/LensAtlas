# Endoscope objective, 6 elements, 1 mm

- lens: US5547457A/embodiment-3
- source: US5547457A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 29.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 6 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 29.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 31.5315 from surface 1.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 29.498 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1802 | 1.51633 / 64.15 | element 1 |
| 2 | 0.7423 | 0.1802 | air |  |
| 3 | infinity | 0.5135 | air |  |
| 4 | 2.5468 | 0.2973 | 1.617 / 62.79 | element 2 |
| 5 | -2.5468 | 0.1757 | air |  |
| 6 | infinity | 0.2027 | 1.883 / 40.78 | stop |
| 7 | infinity | 0.0676 | air |  |
| 8 | infinity | 0.1802 | 1.883 / 40.78 |  |
| 9 | infinity | 0.0135 | air |  |
| 10 | infinity | 0.9009 | 1.52 / 74 |  |
| 11 | infinity | 0.0135 | air |  |
| 12 | infinity | 0.2703 | 1.6228 / 57.06 | element 3 |
| 13 | -1.6216 | 0.045 | air |  |
| 14 | 1.3829 | 0.5856 | 1.65844 / 50.86 | element 4 |
| 15 | -0.882 | 0.1712 | 1.7552 / 27.51 | element 5 |
| 16 | 1.3829 | 0.3423 | air |  |
| 17 | infinity | 0 | air |  |
| 18 | 1.7577 | 0.3153 | 1.7725 / 49.66 | element 6 |
| 19 | infinity | 0.5901 | 1.54814 / 45.78 |  |
| 20 | infinity | 0.1802 | 1.52287 / 59.89 |  |
| 21 | infinity | -0.002 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial image of the object from the last surface of the table |  | -0.002 | mm | 0.001 | printed | text.md, fB |
| ih | image height of the chief ray, magnitude | 29.498 deg | 0.5108 | mm | 0.002 | printed | text.md, image height |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
