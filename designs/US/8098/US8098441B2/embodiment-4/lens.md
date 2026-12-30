# Endoscope objective, 5 elements, 1 mm, f/6.5

- lens: US8098441B2/embodiment-4
- source: US8098441B2
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.5
- half_field_deg: 75.31
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Objective lens for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/6.5, with
a half field of 75.31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.3103 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.2676 | 0.4606 | 1.88815 / 40.76 | element 1 |
| 2 | 0.6968 | 0.551 | air |  |
| 3 | 5.3127 | 0.7344 | 1.73234 / 54.68 | element 2 |
| 4 | infinity | 0.0322 | air |  |
| 5 | infinity | 1.553 | 1.81078 / 40.88 | element 3 |
| 6 | -1.5718 | 0.1181 | air |  |
| 7 | 3.858 | 1.2165 | 1.73234 / 54.68 | element 4 |
| 8 | -1.2105 | 0.3662 | 1.93429 / 18.9 | element 5 |
| 9 | -6.1306 | 0.917 | air |  |
| 10 | infinity | 1.62 | 1.51825 / 64.14 |  |
| 11 | infinity | 0 | air |  |
| 12 | infinity | -0.120568 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.00005 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.9846 | mm | 0.00794 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.86345). The
  patent means something else, or the number was misread.
