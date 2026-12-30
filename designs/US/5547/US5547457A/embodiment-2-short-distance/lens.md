# Endoscope objective, 7 elements, 1 mm

- lens: US5547457A/embodiment-2-short-distance
- source: US5547457A
- example: Embodiment 2, short object distance, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 49.78
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 7 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 49.78 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 5.132 from surface 1.
- Stop: surface 10.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 49.784 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.9304 | 0.2566 | 1.883 / 40.78 | element 1 |
| 2 | 0.9501 | 0.3666 | air |  |
| 3 | infinity | 0.1466 | air |  |
| 4 | infinity | 1.6862 | 1.883 / 40.78 |  |
| 5 | infinity | 0.0806 | air |  |
| 6 | infinity | 0.4692 | 1.60342 / 38.01 | element 2 |
| 7 | -1.6701 | 0.0733 | air |  |
| 8 | infinity | 1.2463 | 1.883 / 40.78 |  |
| 9 | infinity | 0.022 | air |  |
| 10 | infinity | 0.3299 | 1.883 / 40.78 | element 3, stop |
| 11 | -90.7705 | 0.11 | air |  |
| 12 | infinity | 0.2933 | 1.883 / 40.78 |  |
| 13 | infinity | 0.022 | air |  |
| 14 | infinity | 1.4663 | 1.52 / 74 |  |
| 15 | infinity | 0.022 | air |  |
| 16 | infinity | 0.4399 | 1.6228 / 57.06 | element 4 |
| 17 | -2.6393 | 0.0733 | air |  |
| 18 | 2.2507 | 0.9531 | 1.65844 / 50.86 | element 5 |
| 19 | -1.4355 | 0.2786 | 1.7552 / 27.51 | element 6 |
| 20 | 2.2507 | 0.5572 | air |  |
| 21 | infinity | 0 | air |  |
| 22 | 2.8607 | 0.5132 | 1.7725 / 49.66 | element 7 |
| 23 | infinity | 0.9604 | 1.54814 / 45.78 |  |
| 24 | infinity | 0.2933 | 1.52287 / 59.89 |  |
| 25 | infinity | 0.013 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2, short object distance in text.md |
| bf | paraxial image of the object from the last surface of the table |  | 0.013 | mm | 0.001 | printed | text.md, fB |
| ih | image height of the chief ray, magnitude | 49.784 deg | 0.8314 | mm | 0.002 | printed | text.md, image height |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
