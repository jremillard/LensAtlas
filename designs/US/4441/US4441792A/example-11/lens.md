# Projection lens, 5 elements, 1 mm, f/5

- lens: US4441792A/example-11
- source: US4441792A
- example: Example 11, in text.md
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

- Object at a distance of 7.895642 from surface 1.
- Stop: 0.0599 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3879 | 0.1531 | 1.72 / 50.2 | element 1 |
| 2 | -9.0167 | 0.165 | air |  |
| 3 | -0.3786 | 0.0698 | 1.80518 / 25.4 | element 2 |
| 4 | 0.4629 | 0.1477 | air |  |
| 5 | 21.2811 | 0.1962 | 1.697 / 48.5 | element 3 |
| 6 | -0.3036 | 0.1701 | 1.72825 / 28.5 | element 4 |
| 7 | -0.5721 | 0.052 | air |  |
| 8 | 0.7612 | 0.1554 | 1.7725 / 49.6 | element 5 |
| 9 | 6.2487 | 0.497387 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.12343 |  | 0.00123 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent prints D0 = -0.2064, the entrance pupil 0.2064 behind surface 1 as seen from the
  front. The place given here is the one where a real stop gives that pupil. It was calculated.
- The patent does not print the object distance. It was calculated from the printed magnification of
  -0.12343.
