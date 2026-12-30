# Endoscope objective, 6 elements, 1 mm

- lens: US5547457A/embodiment-2
- source: US5547457A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 49.68
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 6 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 49.68 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 8.7464 from surface 1.
- Stop: surface 10.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 49.684 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.8491 | 0.2551 | 1.883 / 40.78 | element 1 |
| 2 | 0.9446 | 0.3644 | air |  |
| 3 | infinity | 0.1458 | air |  |
| 4 | infinity | 1.6764 | 1.883 / 40.78 |  |
| 5 | infinity | 0.0802 | air |  |
| 6 | infinity | 0.4665 | 1.60342 / 38.01 | element 2 |
| 7 | -1.6603 | 0.0729 | air |  |
| 8 | infinity | 1.2391 | 1.883 / 40.78 |  |
| 9 | infinity | 0.0219 | air |  |
| 10 | infinity | 0.328 | 1.883 / 40.78 | stop |
| 11 | infinity | 0.1093 | air |  |
| 12 | infinity | 0.2915 | 1.883 / 40.78 |  |
| 13 | infinity | 0.0219 | air |  |
| 14 | infinity | 1.4577 | 1.52 / 74 |  |
| 15 | infinity | 0.0219 | air |  |
| 16 | infinity | 0.4373 | 1.6228 / 57.06 | element 3 |
| 17 | -2.6239 | 0.0729 | air |  |
| 18 | 2.2376 | 0.9475 | 1.65844 / 50.86 | element 4 |
| 19 | -1.4271 | 0.277 | 1.7552 / 27.51 | element 5 |
| 20 | 2.2376 | 0.5539 | air |  |
| 21 | infinity | 0 | air |  |
| 22 | 2.844 | 0.5102 | 1.7725 / 49.66 | element 6 |
| 23 | infinity | 0.9548 | 1.54814 / 45.78 |  |
| 24 | infinity | 0.2915 | 1.52287 / 59.89 |  |
| 25 | infinity | 0.012 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial image of the object from the last surface of the table |  | 0.012 | mm | 0.001 | printed | text.md, fB |
| ih | image height of the chief ray, magnitude | 49.684 deg | 0.8265 | mm | 0.002 | printed | text.md, image height |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
