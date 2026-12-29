# Converter lens, 4 elements, -94.295 mm, f/1.7

- lens: US4743101A/example-4
- source: US4743101A
- example: Example 4, in text.md
- type: converter lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -94.295
- f_number: 1.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Rear-attachment lens
system". It has 4 elements and one aspheric surface. The focal length is -94.295 mm at f/1.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.731 | 1.2 | 1.883 / 40.8 | element 1 |
| 2 | 17.547 | 7.77 | 1.5927 / 35.3 | element 2 |
| 3 | -38.741 | 1.83 | air |  |
| 4 | -29.919 | 1.2 | 1.83481 / 42.7 | element 3 |
| 5 | -273.38 | 0.1 | air |  |
| 6 | -509.078 | 2.09 | 1.48749 / 70.1 | element 4, asphere |
| 7 | -193.828 | -95.645761 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.71E-05 | 7.34E-09 | 3.51E-12 | 8.29E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -94.295 | mm | 0.377 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
