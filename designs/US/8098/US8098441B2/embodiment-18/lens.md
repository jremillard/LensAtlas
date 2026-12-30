# Endoscope objective, 5 elements, 1 mm, f/7.9

- lens: US8098441B2/embodiment-18
- source: US8098441B2
- example: Embodiment 18, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 7.9
- half_field_deg: 81.68
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Objective lens for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/7.9, with
a half field of 81.68 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 81.682 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.2316 | 0.2383 | 1.88815 / 40.76 | element 1 |
| 2 | 0.7298 | 0.4493 | air |  |
| 3 | 5.8354 | 1.0961 | 1.93429 / 18.9 | element 2 |
| 4 | infinity | 0.0204 | air |  |
| 5 | infinity | 1.7021 | 1.83945 / 42.71 | element 3 |
| 6 | -1.5523 | 0.0681 | air |  |
| 7 | 2.3645 | 1.2936 | 1.48915 / 70.23 | element 4 |
| 8 | -1.4515 | 0.2451 | 1.93429 / 18.9 | element 5 |
| 9 | -4.6058 | 0.0681 | air |  |
| 10 | infinity | 0.2111 | 1.51563 / 75 |  |
| 11 | infinity | 0.4582 | air |  |
| 12 | infinity | 0.2723 | 1.52498 / 59.89 |  |
| 13 | infinity | 0.0204 | air |  |
| 14 | infinity | 0.6808 | 1.51825 / 64.14 |  |
| 15 | infinity | 0.4425 | 1.50792 / 63 |  |
| 16 | infinity | 0 | air |  |
| 17 | infinity | -0.072757 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 18 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.6286 | mm | 0.00651 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.53365). The
  patent means something else, or the number was misread.
