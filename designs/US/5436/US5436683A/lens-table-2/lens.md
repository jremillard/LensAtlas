# Telephoto lens, 9 elements, 36 mm, f/3.6

- lens: US5436683A/lens-table-2
- source: US5436683A
- example: Lens table 2, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 3.6
- half_field_deg: 0.89
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Camera capable of panorama phototaking". It
has 9 elements with spherical surfaces only. The focal length is 36 mm at f/3.6, with a half field
of 0.89 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 0.8855 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.084 | 3.3 | 1.6516 / 58.5 | element 1 |
| 2 | 29.635 | 2.2 | air |  |
| 3 | -25.459 | 2 | 1.79668 / 45.4 | element 2 |
| 4 | 9.975 | 5.8 | 1.57501 / 41.5 | element 3 |
| 5 | -58.5 | 0.6 | air |  |
| 6 | 27.987 | 4.5 | 1.6228 / 57 | element 4 |
| 7 | -11.96 | 1.7 | 1.86074 / 23 | element 5 |
| 8 | -17.739 | 2.65 | air |  |
| 9 | 162.697 | 1.2 | 1.6727 / 32.2 | element 6 |
| 10 | -162.697 | 10.682 | air |  |
| 11 | -40.199 | 2.7 | 1.79504 / 28.6 | element 7 |
| 12 | -16.389 | 1.7 | air |  |
| 13 | -15.798 | 1.2 | 1.80384 / 33.9 | element 8 |
| 14 | -37.517 | 2.3 | air |  |
| 15 | -14.368 | 1.3 | 1.79668 / 45.4 | element 9 |
| 16 | -67.522 | 9.512793 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Lens table 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.0778 | mm | 0.0363 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 9.51279). The
  patent means something else, or the number was misread.
- The space after surface 10 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
