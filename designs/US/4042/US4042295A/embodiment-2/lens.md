# Endoscope objective, 4 elements, 1.506 mm, f/2.5

- lens: US4042295A/embodiment-2
- source: US4042295A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.506
- f_number: 2.5
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Inc. from the patent "Retrofocus-type objective for
endoscopes". It has 4 elements with spherical surfaces only. The focal length is 1.506 mm at f/2.5,
with a half field of 27.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.51633 / 64.1 | element 1 |
| 2 | 1.392 | 0.4 | air |  |
| 3 | infinity | 2.4 | 1.8061 / 40.8 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | infinity | 2.2 | 1.8061 / 40.8 |  |
| 6 | infinity | 1.424 | air |  |
| 7 | infinity | 1 | 1.6968 / 55.7 | element 2 |
| 8 | -4.09 | 0.2 | air |  |
| 9 | 3.902 | 1.5 | 1.62041 / 60.3 | element 3 |
| 10 | -2.19 | 0.5 | 1.78472 / 25.7 | element 4 |
| 11 | -6.541 | 3.330814 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.506 | mm | 0.00602 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.901 | mm | 0.0116 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 3.33081). The
  patent means something else, or the number was misread.
- The space after surface 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
