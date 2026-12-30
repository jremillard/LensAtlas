# Endoscope objective, 5 elements, 1 mm, f/5.6

- lens: US9140888B2/example-6
- source: US9140888B2
- example: Example 6, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by HOYA CORPORATION from the patent "Objective lens for endoscope, and
endoscope". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/5.6, with
a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.217 | 0.861 | 1.883 / 40.8 | element 1 |
| 2 | 1 | 0.609 | air |  |
| 3 | infinity | 1.535 | 1.92286 / 18.9 | element 2 |
| 4 | -5.935 | 0.062 | air |  |
| 5 | infinity | 0.094 | air | stop |
| 6 | -3.191 | 1.454 | 1.7725 / 49.6 | element 3 |
| 7 | -1.651 | 0.059 | air |  |
| 8 | 4.769 | 0.354 | 1.92286 / 18.9 | element 4 |
| 9 | 1.728 | 1.163 | 1.72916 / 54.7 | element 5 |
| 10 | -3.622 | 0.983 | air |  |
| 11 | infinity | 1.181 | 1.51633 / 64.1 |  |
| 12 | infinity | 0.543 | 1.51 / 64.1 |  |
| 13 | infinity | -0.15225 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| ih | image height of the chief ray, magnitude | 45.0 deg | 1.49 | mm | 0.0298 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.773622). The
  patent means something else, or the number was misread.
