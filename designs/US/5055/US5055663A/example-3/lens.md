# Laser scanning lens, 6 elements, 151.049 mm, f/5.5

- lens: US5055663A/example-3
- source: US5055663A
- example: Example 3, in text.md
- type: laser scanning lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 151.049
- f_number: 5.5
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A laser scanning lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Optical scanning
system and method for adjusting thereof". It has 6 elements with spherical surfaces only. The focal
length is 151.049 mm at f/5.5, with a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 96.78 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.222 | 13 | 1.89785 | element 1 |
| 2 | -120.493 | 11.454 | air |  |
| 3 | -126.761 | 22.148 | 1.80593 | element 2 |
| 4 | -97.368 | 1.5 | air |  |
| 5 | -353.605 | 19.819 | 1.80593 | element 3 |
| 6 | -178.572 | 1.5 | air |  |
| 7 | 1053.258 | 19.613 | 1.80593 | element 4 |
| 8 | -533.913 | 1.5 | air |  |
| 9 | 223.111 | 35 | 1.80593 | element 5 |
| 10 | 410.65 | 4.834 | air |  |
| 11 | 161.395 | 40 | 1.80593 | element 6 |
| 12 | 118.695 | 129.914556 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 151.049 | mm | 0.604 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
