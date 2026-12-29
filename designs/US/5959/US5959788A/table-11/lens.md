# Telephoto lens, 6 elements, 100 mm, f/3.5

- lens: US5959788A/table-11
- source: US5959788A
- example: Table 11, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens with small
chromatic aberration and image readout apparatus". It has 6 elements with spherical surfaces only.
The focal length is 100 mm at f/3.5, with a half field of 11.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.583 | 9.67 | 1.497 / 81.6 | element 1 |
| 2 | 650.085 | 0.39 | air |  |
| 3 | 29.227 | 5.47 | 1.62041 / 60.3 | element 2 |
| 4 | 73.789 | 1.07 | air |  |
| 5 | 194.591 | 2.4 | 1.6134 / 43.8 | element 3 |
| 6 | 20.106 | 22.53 | air |  |
| 7 | -19.387 | 2.33 | 1.6134 / 43.8 | element 4 |
| 8 | -201.906 | 0 | air |  |
| 9 | -201.906 | 8.21 | 1.5924 / 68.3 | element 5 |
| 10 | -30.354 | 0.39 | air |  |
| 11 | -331.071 | 6.85 | 1.63854 / 55.5 | element 6 |
| 12 | -44.946 | 55.866774 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 11 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.593 | mm | 0.05 | printed | lens table of Table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 55.8668). The
  patent means something else, or the number was misread.
