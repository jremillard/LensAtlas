# Camera lens, 16 elements, 14.9 mm, f/2.1

- lens: US5978150A/embodiment-2
- source: US5978150A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.9
- f_number: 2.1
- half_field_deg: 20.26
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 14.9 mm at f/2.1, with a half field of 20.26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.26 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.5168 / 64.1 |  |
| 2 | infinity | 2 | air |  |
| 3 | 95.149 | 1.8 | 1.80518 / 25.3 | element 1 |
| 4 | 32.5 | 7.5 | 1.6935 / 53.7 | element 2 |
| 5 | 450.818 | 0.2 | air |  |
| 6 | 35.766 | 5 | 1.67025 / 57.5 | element 3 |
| 7 | 128.037 | 0.543 | air |  |
| 8 | 52.414 | 1.2 | 1.744 / 45 | element 4 |
| 9 | 18.713 | 5.8 | air |  |
| 10 | -78.828 | 1.1 | 1.74443 / 49.5 | element 5 |
| 11 | 33.009 | 5 | 1.80518 / 25.3 | element 6 |
| 12 | -61.573 | 1 | air |  |
| 13 | -70 | 1 | 1.77279 / 49.5 | element 7 |
| 14 | 48.774 | 48.147 | air |  |
| 15 | 85.366 | 2.4 | 1.49782 / 82.5 | element 8 |
| 16 | -51.796 | 0.2 | air |  |
| 17 | 26.828 | 2.2 | 1.49782 / 82.5 | element 9 |
| 18 | 135.689 | 1.839 | air |  |
| 19 | -125.126 | 2.4 | 1.80518 / 25.3 | element 10 |
| 20 | -22 | 1 | 1.6172 / 54 | element 11 |
| 21 | 42.781 | 3 | air |  |
| 22 | -17.301 | 1 | 1.6228 / 57 | element 12 |
| 23 | -263.797 | 12.305 | air |  |
| 24 | -66.992 | 3.5 | 1.77279 / 49.5 | element 13 |
| 25 | -20.832 | 0.2 | air |  |
| 26 | -123.185 | 5.5 | 1.49782 / 82.5 | element 14 |
| 27 | -15.5 | 1 | 1.80518 / 25.3 | element 15 |
| 28 | -40.78 | 0.2 | air |  |
| 29 | 28.524 | 4 | 1.49782 / 82.5 | element 16 |
| 30 | -141.037 | 37.119163 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.9 | mm | 0.0596 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.421 | mm | 0.15 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 37.1192). The
  patent means something else, or the number was misread.
- The space after surface 7, 14, 18, 23 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
