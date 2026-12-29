# Projection lens, 6 elements, 1 mm, f/5

- lens: US4441792A/example-21
- source: US4441792A
- example: Example 21, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5
- half_field_deg: 12.6
- wavelength_um: 0.5876
- reading: program
- magnification: -0.12343

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Telecentric projection lenses". It has
6 elements with spherical surfaces only. The focal length is 1 mm at f/5, with a half field of 12.6
degrees, at a magnification of -0.12343.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 8.113378 from surface 1.
- Stop: 0.0079 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4133 | 0.1413 | 1.72 / 50.2 | element 1 |
| 2 | -2.4883 | 0.1479 | air |  |
| 3 | -0.4097 | 0.0848 | 1.80518 / 25.4 | element 2 |
| 4 | 0.5148 | 0.1134 | air |  |
| 5 | -0.5332 | 0.1512 | 1.60311 / 60.7 | element 3 |
| 6 | -0.4298 | 0.1092 | air |  |
| 7 | 1.1578 | 0.1559 | 1.697 / 48.5 | element 4 |
| 8 | -2.0472 | 0.1053 | air |  |
| 9 | 0.9246 | 0.0956 | 1.7725 / 49.6 | element 5 |
| 10 | -24.8952 | 0.1017 | 1.80518 / 25.4 | element 6 |
| 11 | 2.4866 | 0.399703 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 21 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.12343 |  | 0.00123 | printed | lens table of Example 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent does not print the object distance. It was calculated from the printed magnification of
  -0.12343.
