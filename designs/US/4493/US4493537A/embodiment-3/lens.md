# Endoscope objective, 5 elements, 1 mm

- lens: US4493537A/embodiment-3
- source: US4493537A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 57.78
- wavelength_um: 0.5876
- reading: program
- numerical_aperture: 0.0129

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm, with a
numerical aperture of 0.0129, with a half field of 57.78 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.0129.
- Half field: 57.785 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.6504 | 0.5001 | 1.58913 / 60.97 | element 1 |
| 2 | 0.8479 | 1.2476 | air |  |
| 3 | infinity | 0.377 | air | stop |
| 4 | -63.1598 | 1.0635 | 1.6968 / 55.52 | element 2 |
| 5 | -2.4379 | 0.1251 | air |  |
| 6 | 7.231 | 1.1253 | 1.51728 / 69.56 | element 3 |
| 7 | -3.0381 | 0.1255 | air |  |
| 8 | 2.6453 | 1.8743 | 1.618 / 63.38 | element 4 |
| 9 | -1.6289 | 0.4375 | 1.84666 / 23.9 | element 5 |
| 10 | -812.0951 | 0.773 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- The image height IH = 0.881 at the edge of the field.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
