# Endoscope objective, 5 elements, 1 mm, f/6.79

- lens: US8098441B2/embodiment-1
- source: US8098441B2
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.79
- half_field_deg: 80.74
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Objective lens for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/6.79,
with a half field of 80.74 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80.737 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.1898 | 0.4642 | 1.88815 / 40.76 | element 1 |
| 2 | 0.8149 | 0.6108 | air |  |
| 3 | 8.5567 | 1.124 | 1.81078 / 40.88 | element 2 |
| 4 | infinity | 0.0421 | air |  |
| 5 | infinity | 0.3665 | 1.51965 / 75 |  |
| 6 | infinity | 0.0313 | air |  |
| 7 | infinity | 1.2339 | 1.81078 / 40.88 | element 3 |
| 8 | -1.7861 | 0.1344 | air |  |
| 9 | 3.3987 | 1.2217 | 1.72341 / 50.23 | element 4 |
| 10 | -1.4184 | 0.3665 | 1.93429 / 18.9 | element 5 |
| 11 | -9.6782 | 1.0079 | air |  |
| 12 | infinity | 1.67 | 1.51825 / 64.14 |  |
| 13 | infinity | 0 | air |  |
| 14 | infinity | -0.114135 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.99997 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.1096 | mm | 0.00844 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.99372). The
  patent means something else, or the number was misread.
