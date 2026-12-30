# Endoscope objective, 5 elements, 1 mm, f/4.88

- lens: US8098441B2/embodiment-2
- source: US8098441B2
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.88
- half_field_deg: 81.06
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Objective lens for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/4.88,
with a half field of 81.06 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 81.0595 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.2528 | 0.4798 | 1.88815 / 40.76 | element 1 |
| 2 | 0.8636 | 0.943 | air |  |
| 3 | 11.6095 | 0.9842 | 1.81078 / 40.88 | element 2 |
| 4 | infinity | 0.0343 | air |  |
| 5 | infinity | 1.6667 | 1.81078 / 40.88 | element 3 |
| 6 | -1.8605 | 0.123 | air |  |
| 7 | 4.3282 | 1.2672 | 1.73234 / 54.68 | element 4 |
| 8 | -1.4322 | 0.3814 | 1.93429 / 18.9 | element 5 |
| 9 | -6.5205 | 0.1722 | air |  |
| 10 | infinity | 0.3814 | 1.51965 / 75 |  |
| 11 | infinity | 0.5905 | air |  |
| 12 | infinity | 1.6874 | 1.51825 / 64.14 |  |
| 13 | infinity | 0 | air |  |
| 14 | infinity | -0.110263 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.7056 | mm | 0.00682 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 2.01483). The
  patent means something else, or the number was misread.
