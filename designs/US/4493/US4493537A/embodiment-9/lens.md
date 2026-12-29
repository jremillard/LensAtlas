# Endoscope objective, 5 elements, 1 mm

- lens: US4493537A/embodiment-9
- source: US4493537A
- example: Embodiment 9, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 60.09
- wavelength_um: 0.5876
- reading: program
- numerical_aperture: 0.013

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm, with a
numerical aperture of 0.013, with a half field of 60.09 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.013.
- Half field: 60.095 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.346 | 0.5277 | 1.58913 / 60.97 | element 1 |
| 2 | 0.88 | 1.2771 | air |  |
| 3 | infinity | 0.38 | air | stop |
| 4 | -31.03 | 1.0872 | 1.67 / 57.33 | element 2 |
| 5 | -2.242 | 0.101 | air |  |
| 6 | 10.204 | 1.1505 | 1.51728 / 69.56 | element 3 |
| 7 | -2.993 | 0.101 | air |  |
| 8 | 2.764 | 2.0202 | 1.618 / 63.38 | element 4 |
| 9 | -1.618 | 0.4433 | 1.84666 / 23.9 | element 5 |
| 10 | -73.4376 | 0.762 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- The image height IH = 0.899 at the edge of the field.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
