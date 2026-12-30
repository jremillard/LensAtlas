# Endoscope objective, 7 elements, 1 mm

- lens: US5547457A/embodiment-1-short-distance
- source: US5547457A
- example: Embodiment 1, short object distance, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 50.17
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 7 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 50.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10.3374 from surface 1.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 50.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2872 | 1.883 / 40.78 | element 1 |
| 2 | 0.8902 | 0.4307 | air |  |
| 3 | infinity | 0.5528 | air |  |
| 4 | infinity | 0.7897 | 1.6393 / 44.88 | element 2 |
| 5 | -1.5549 | 0.4666 | air |  |
| 6 | 68.4235 | 0.323 | 1.883 / 40.78 | element 3, stop |
| 7 | infinity | 0.1077 | air |  |
| 8 | infinity | 0.2872 | 1.883 / 40.78 |  |
| 9 | infinity | 0.0215 | air |  |
| 10 | infinity | 1.4358 | 1.52 / 74 |  |
| 11 | infinity | 0.0215 | air |  |
| 12 | infinity | 0.4307 | 1.6228 / 57.06 | element 4 |
| 13 | -2.5844 | 0.0718 | air |  |
| 14 | 2.2039 | 0.9332 | 1.65844 / 50.86 | element 5 |
| 15 | -1.4056 | 0.2728 | 1.7552 / 27.51 | element 6 |
| 16 | 2.2039 | 0.5456 | air |  |
| 17 | infinity | 0 | air |  |
| 18 | 2.8011 | 0.5025 | 1.7725 / 49.66 | element 7 |
| 19 | infinity | 0.9404 | 1.54814 / 45.78 |  |
| 20 | infinity | 0.2872 | 1.52287 / 59.89 |  |
| 21 | infinity | 0.011 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1, short object distance in text.md |
| bf | paraxial image of the object from the last surface of the table |  | 0.011 | mm | 0.001 | printed | text.md, fB |
| ih | image height of the chief ray, magnitude | 50.17 deg | 0.8141 | mm | 0.002 | printed | text.md, image height |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
