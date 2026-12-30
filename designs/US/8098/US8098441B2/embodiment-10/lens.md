# Endoscope objective, 5 elements, 1 mm, f/6.48

- lens: US8098441B2/embodiment-10
- source: US8098441B2
- example: Embodiment 10, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.48
- half_field_deg: 71.8
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Objective lens for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/6.48,
with a half field of 71.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 71.8028 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.8275 | 0.4551 | 1.88815 / 40.76 | element 1 |
| 2 | 0.7076 | 0.5327 | air |  |
| 3 | 10.2259 | 0.9734 | 1.88815 / 40.76 | element 2 |
| 4 | infinity | 0.105 | air |  |
| 5 | 11.7457 | 1.3614 | 1.74706 / 27.79 | element 3 |
| 6 | -1.5076 | 0.1167 | air |  |
| 7 | 4.3255 | 1.2019 | 1.73234 / 54.68 | element 4 |
| 8 | -1.1669 | 0.3618 | 1.93429 / 18.9 | element 5 |
| 9 | -5.4787 | 0.98 | air |  |
| 10 | infinity | 1.5889 | 1.51825 / 64.14 |  |
| 11 | infinity | 0 | air |  |
| 12 | infinity | -0.11523 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 10 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.0353 | mm | 0.00814 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.9113). The
  patent means something else, or the number was misread.
