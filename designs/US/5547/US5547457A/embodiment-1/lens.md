# Endoscope objective, 6 elements, 1 mm

- lens: US5547457A/embodiment-1
- source: US5547457A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 50.13
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 6 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 50.13 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 42.796 from surface 1.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 50.135 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2853 | 1.883 / 40.78 | element 1 |
| 2 | 0.8845 | 0.428 | air |  |
| 3 | infinity | 0.5492 | air |  |
| 4 | infinity | 0.7846 | 1.6393 / 44.88 | element 2 |
| 5 | -1.5449 | 0.4636 | air |  |
| 6 | infinity | 0.321 | 1.883 / 40.78 | stop |
| 7 | infinity | 0.107 | air |  |
| 8 | infinity | 0.2853 | 1.883 / 40.78 |  |
| 9 | infinity | 0.0214 | air |  |
| 10 | infinity | 1.4265 | 1.52 / 74 |  |
| 11 | infinity | 0.0214 | air |  |
| 12 | infinity | 0.428 | 1.6228 / 57.06 | element 3 |
| 13 | -2.5678 | 0.0713 | air |  |
| 14 | 2.1897 | 0.9272 | 1.65844 / 50.86 | element 4 |
| 15 | -1.3966 | 0.271 | 1.7552 / 27.51 | element 5 |
| 16 | 2.1897 | 0.5421 | air |  |
| 17 | infinity | 0 | air |  |
| 18 | 2.7832 | 0.4993 | 1.7725 / 49.66 | element 6 |
| 19 | infinity | 0.9344 | 1.54814 / 45.78 |  |
| 20 | infinity | 0.2853 | 1.52287 / 59.89 |  |
| 21 | infinity | 0.021 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial image of the object from the last surface of the table |  | 0.021 | mm | 0.001 | printed | text.md, fB |
| ih | image height of the chief ray, magnitude | 50.135 deg | 0.8088 | mm | 0.002 | printed | text.md, image height |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
