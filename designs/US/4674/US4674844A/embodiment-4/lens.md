# Endoscope objective, 6 elements, 1 mm, f/3.78

- lens: US4674844A/embodiment-4
- source: US4674844A
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.78
- half_field_deg: 57.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endscope". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.78, with
a half field of 57.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2533 | 1.51633 / 64.15 | element 1 |
| 2 | 0.6947 | 1.2665 | air |  |
| 3 | 1.1738 | 0.2533 | 1.741 / 52.68 | element 2 |
| 4 | -9.5318 | 0.0507 | air |  |
| 5 | infinity | 0.0507 | air | stop |
| 6 | 1.7243 | 0.5572 | 1.51633 / 64.15 | element 3 |
| 7 | -0.522 | 0.2026 | 1.80518 / 25.43 | element 4 |
| 8 | -0.9198 | 0.4008 | air |  |
| 9 | -0.547 | 0.2026 | 1.5927 / 35.29 | element 5 |
| 10 | 1.9496 | 0.4559 | 1.8061 / 40.95 | element 6 |
| 11 | -2.4895 | 0.377132 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| ih | image height of the chief ray, magnitude | 57.5 deg | 1.0091 | mm | 0.0202 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.944316). The
  patent means something else, or the number was misread.
