# Copying lens, 6 elements, 100.084 mm, f/16

- lens: US4753522A/example-2-hot
- source: US4753522A
- example: Example 2 at 70 °C, in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100.084
- f_number: 16
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program
- magnification: 1

## Description

A copying lens by Ricoh Company, Ltd. from the patent "Plastic lens assembly for use in copying
machines". It has 6 elements with spherical surfaces only. The focal length is 100.084 mm at f/16,
with a half field of 22 degrees, at a magnification of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 189.331751 from surface 1.
- Stop: 0.658 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.183 | 4.831 | 1.64 | element 1 |
| 2 | 30.987 | 0.077 | air |  |
| 3 | 25.591 | 3.962 | 1.57798 | element 2 |
| 4 | 17.487 | 0.659 | air |  |
| 5 | -33.728 | 2.837 | 1.48491 | element 3 |
| 6 | -23.731 | 1.316 | air |  |
| 7 | 23.731 | 2.837 | 1.48491 | element 4 |
| 8 | 33.728 | 0.659 | air |  |
| 9 | -17.487 | 3.962 | 1.57798 | element 5 |
| 10 | -25.591 | 0.077 | air |  |
| 11 | -30.987 | 4.831 | 1.64 | element 6 |
| 12 | -24.183 | 189.331751 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.084 | mm | 0.4 | printed | lens table of Example 2 at 70 °C in text.md |
| m | magnification, absolute value, object at the given distance |  | 1 |  | 0.5 | printed | lens table of Example 2 at 70 °C in text.md |

## Printed but not compared

- An image height Y of 81 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that the lens is symmetrical with respect to the aperture stop. The middle of
  the space is taken.
- This is Example 2 at 70 °C and 95% humidity.
- The patent does not print the object distance. The lens is symmetrical, so it is taken at a
  magnification of -1.
