# Laser scanning lens, 7 elements, 151.05 mm, f/5.5

- lens: US5055663A/example-6
- source: US5055663A
- example: Example 6, in text.md
- type: laser scanning lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 151.05
- f_number: 5.5
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A laser scanning lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Optical scanning
system and method for adjusting thereof". It has 7 elements with spherical surfaces only. The focal
length is 151.05 mm at f/5.5, with a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 98.841 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.152 | 13 | 1.70425 | element 1 |
| 2 | -111.735 | 9.165 | air |  |
| 3 | -105.164 | 26.743 | 1.70425 | element 2 |
| 4 | -96.591 | 1.5 | air |  |
| 5 | -356.941 | 20.496 | 1.70425 | element 3 |
| 6 | -175.795 | 1.5 | air |  |
| 7 | 3096.44 | 19.698 | 1.70425 | element 4 |
| 8 | -416.198 | 1.5 | air |  |
| 9 | 330.069 | 19.072 | 1.70425 | element 5 |
| 10 | 1718.947 | 1.5 | air |  |
| 11 | 185.035 | 35 | 1.70425 | element 6 |
| 12 | 251.877 | 1.5 | air |  |
| 13 | 208.839 | 40 | 1.70425 | element 7 |
| 14 | 120.211 | 116.110801 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 151.05 | mm | 0.604 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
