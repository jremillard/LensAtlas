# Telephoto lens, 9 elements, 105 mm, f/2.84

- lens: US5519540A/embodiment-4
- source: US5519540A
- example: Embodiment 4, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 105
- f_number: 2.84
- half_field_deg: 8.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Taking lens for underwater camera". It has 9
elements with spherical surfaces only. The focal length is 105 mm at f/2.84, with a half field of
8.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | 1.5168 / 64.1 |  |
| 2 | infinity | 45.3697 | air |  |
| 3 | 79.083 | 5.2 | 1.6935 / 53.7 | element 1 |
| 4 | -469.898 | 0.5 | air |  |
| 5 | 34.439 | 5.8 | 1.717 / 48.1 | element 2 |
| 6 | 89.16 | 1.5 | air |  |
| 7 | 238.015 | 1.8 | 1.69895 / 30 | element 3 |
| 8 | 28.653 | 21.0513 | air |  |
| 9 | -28.174 | 1.8 | 1.62588 / 35.7 | element 4 |
| 10 | -5000 | 7 | 1.78797 / 47.5 | element 5 |
| 11 | -37.123 | 0.5 | air |  |
| 12 | 144.075 | 4.5 | 1.6935 / 53.7 | element 6 |
| 13 | -111.214 | 3.3988 | air |  |
| 14 | -539.646 | 3.5 | 1.74077 / 27.6 | element 7 |
| 15 | -64.266 | 5.8 | air |  |
| 16 | -51.846 | 2 | 1.79668 / 45.4 | element 8 |
| 17 | 43.104 | 9.8 | air |  |
| 18 | 49.665 | 6 | 1.53172 / 49 | element 9 |
| 19 | -247.379 | 42.582413 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 105 | mm | 0.42 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 42.583 | mm | 0.17 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 2, 8, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
