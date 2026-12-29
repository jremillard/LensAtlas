# Projection lens, 5 elements, 1 mm, f/5

- lens: US4441792A/example-8
- source: US4441792A
- example: Example 8, in text.md
- type: projection lens
- elements: 5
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
5 elements with spherical surfaces only. The focal length is 1 mm at f/5, with a half field of 12.6
degrees, at a magnification of -0.12343.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 8.141945 from surface 1.
- Stop: 0.0344 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3482 | 0.1182 | 1.72 / 50.2 | element 1 |
| 2 | -4.0406 | 0.1449 | air |  |
| 3 | -0.3748 | 0.0764 | 1.80518 / 25.4 | element 2 |
| 4 | 0.3816 | 0.1265 | air |  |
| 5 | 1.7347 | 0.2061 | 1.697 / 48.5 | element 3 |
| 6 | -0.4603 | 0.1757 | 1.72825 / 28.5 | element 4 |
| 7 | -0.7049 | 0.0618 | air |  |
| 8 | 0.8119 | 0.1439 | 1.7725 / 49.6 | element 5 |
| 9 | 8.081 | 0.438395 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.12343 |  | 0.00123 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent does not print the object distance. It was calculated from the printed magnification of
  -0.12343.
