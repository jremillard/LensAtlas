# Endoscope objective, 5 elements, 1 mm

- lens: US4493537A/embodiment-13
- source: US4493537A
- example: Embodiment 13, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 59
- wavelength_um: 0.5876
- reading: program
- numerical_aperture: 0.0129

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm, with a
numerical aperture of 0.0129, with a half field of 59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.0129.
- Half field: 59.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.309 | 0.444 | 1.58913 / 60.97 | element 1 |
| 2 | 0.833 | 1.262 | air |  |
| 3 | infinity | 0.375 | air | stop |
| 4 | -31.892 | 1.036 | 1.6968 / 55.52 | element 2 |
| 5 | -2.305 | 0.099 | air |  |
| 6 | 10.489 | 1.045 | 1.51728 / 69.56 | element 3 |
| 7 | -2.934 | 0.099 | air |  |
| 8 | 2.852 | 1.825 | 1.618 / 63.38 | element 4 |
| 9 | -1.638 | 0.434 | 1.84666 / 23.9 | element 5 |
| 10 | -22.031 | 0.974 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- The image height IH = 0.89 at the edge of the field.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
