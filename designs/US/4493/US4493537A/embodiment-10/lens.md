# Endoscope objective, 5 elements, 1 mm

- lens: US4493537A/embodiment-10
- source: US4493537A
- example: Embodiment 10, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 58.8
- wavelength_um: 0.5876
- reading: program
- numerical_aperture: 0.0129

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm, with a
numerical aperture of 0.0129, with a half field of 58.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.0129.
- Half field: 58.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.582 | 0.523 | 1.58913 / 60.97 | element 1 |
| 2 | 0.872 | 1.264 | air |  |
| 3 | infinity | 0.376 | air | stop |
| 4 | -31.949 | 1.076 | 1.6968 / 55.52 | element 2 |
| 5 | -2.309 | 0.125 | air |  |
| 6 | 10.102 | 1.139 | 1.51728 / 69.56 | element 3 |
| 7 | -2.963 | 0.125 | air |  |
| 8 | 3.074 | 1.965 | 1.69249 / 58.56 | element 4 |
| 9 | -1.602 | 0.439 | 1.92286 / 21.29 | element 5 |
| 10 | -36.333 | 0.853 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- The image height IH = 0.89 at the edge of the field.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
