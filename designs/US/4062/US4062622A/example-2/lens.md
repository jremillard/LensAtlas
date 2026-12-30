# Wide-angle lens, 8 elements, 100 mm, f/4

- lens: US4062622A/example-2
- source: US4062622A
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Small size retrofocus wide
angle photographic lens". It has 8 elements with spherical surfaces only. The focal length is 100 mm
at f/4, with a half field of 47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4.8785 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 231.621 | 17.074 | 1.62041 / 60.3 | element 1 |
| 2 | 690.278 | 0.488 | air |  |
| 3 | 94.2 | 5.854 | 1.62041 / 60.3 | element 2 |
| 4 | 39.421 | 24.879 | air |  |
| 5 | 104.883 | 5.854 | 1.62299 / 58.1 | element 3 |
| 6 | 40.09 | 9.757 | air |  |
| 7 | 160.983 | 52.198 | 1.71736 / 29.5 | element 4 |
| 8 | -157.569 | 9.757 | air |  |
| 9 | -487.829 | 13.952 | 1.63854 / 55.4 | element 5 |
| 10 | -81.711 | 0.537 | air |  |
| 11 | -229.279 | 5.854 | 1.80518 / 25.4 | element 6 |
| 12 | 138.348 | 4.878 | air |  |
| 13 | 9620.601 | 13.025 | 1.48749 / 70.1 | element 7 |
| 14 | -58.393 | 0.488 | air |  |
| 15 | -380.506 | 8.342 | 1.51633 / 64.1 | element 8 |
| 16 | -156.056 | 180.767455 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 180.77 | mm | 0.723 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The diaphragm lies between the fourth and the fifth group (text). The place within this space is
  not printed, the middle is used.
- d10 is printed as "d10 - 0.537" in the example and as 0.537 in claim 6. The dash is an equals
  sign: the space is 0.537.
- Claim 6 prints r12 = 38.348 and d12 = 44.878 by mistake. The numbers of the example give the
  printed focal length and back focus.
