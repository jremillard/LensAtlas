# Telephoto lens, 12 elements, 210 mm, f/4.5

- lens: US4392724A/embodiment-6
- source: US4392724A
- example: Embodiment 6, in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 210
- f_number: 4.5
- half_field_deg: 5.88
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nippon Kogaku K.K. from the patent "Lens system capable of short distance
photography". It has 12 elements with spherical surfaces only. The focal length is 210 mm at f/4.5,
with a half field of 5.88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.875 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.301 | 9.5 | 1.6968 / 55.6 | element 1 |
| 2 | 9668.693 | 3.1 | air |  |
| 3 | 42.374 | 11.5 | 1.62041 / 60.3 | element 2 |
| 4 | 68.455 | 2.5 | air |  |
| 5 | 3944.716 | 5.6 | 1.72825 / 28.3 | element 3 |
| 6 | 28.393 | 25.716 | air |  |
| 7 | -41.143 | 3.9 | 1.59551 / 39.2 | element 4 |
| 8 | -48.91 | 4.1 | air |  |
| 9 | 165.842 | 5 | 1.7335 / 51.1 | element 5 |
| 10 | -76.597 | 13.83 | air |  |
| 11 | 35.545 | 1 | 1.79668 / 45.5 | element 6 |
| 12 | 17.78 | 1.8 | air |  |
| 13 | 32.293 | 4.8 | 1.59507 / 35.6 | element 7 |
| 14 | -25.322 | 1 | air |  |
| 15 | -25.59 | 1 | 1.77279 / 49.4 | element 8 |
| 16 | 40.631 | 2.75 | 1.59507 / 35.5 | element 9 |
| 17 | 136.476 | 14.29 | air |  |
| 18 | 109.029 | 1.5 | 1.79631 / 41 | element 10 |
| 19 | 37.535 | 10 | 1.51823 / 59 | element 11 |
| 20 | -23.34 | 0.1 | air |  |
| 21 | -87.1 | 1 | 1.78797 / 47.5 | element 12 |
| 22 | 83.34 | 43.600078 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 210 | mm | 0.84 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6, 10 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
