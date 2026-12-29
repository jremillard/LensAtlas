# Endoscope objective, 4 elements, 1.465 mm, f/3.5

- lens: US4042295A/embodiment-1
- source: US4042295A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.465
- f_number: 3.5
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Inc. from the patent "Retrofocus-type objective for
endoscopes". It has 4 elements with spherical surfaces only. The focal length is 1.465 mm at f/3.5,
with a half field of 44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.51633 / 64.1 | element 1 |
| 2 | 1.685 | 5.36 | air |  |
| 3 | -7.54 | 1 | 1.6968 / 55.7 | element 2 |
| 4 | -3.2 | 0.2 | air |  |
| 5 | 3.127 | 1.6 | 1.62041 / 60.3 | element 3 |
| 6 | -2.483 | 0.55 | 1.84666 / 23.9 | element 4 |
| 7 | -8.619 | 3.127941 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.465 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.961 | mm | 0.0118 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 3.12794). The
  patent means something else, or the number was misread.
