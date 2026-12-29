# Copying lens, 6 elements, 100.003 mm, f/16

- lens: US4753522A/example-2
- source: US4753522A
- example: Example 2, in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100.003
- f_number: 16
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program
- magnification: 1

## Description

A copying lens by Ricoh Company, Ltd. from the patent "Plastic lens assembly for use in copying
machines". It has 6 elements with spherical surfaces only. The focal length is 100.003 mm at f/16,
with a half field of 22 degrees, at a magnification of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 189.217966 from surface 1.
- Stop: 0.658 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.183 | 4.831 | 1.64 / 60.09 | element 1 |
| 2 | 30.987 | 0.077 | air |  |
| 3 | 25.489 | 3.946 | 1.585 / 29.3 | element 2 |
| 4 | 17.417 | 0.659 | air |  |
| 5 | -33.588 | 2.825 | 1.492 / 60.5 | element 3 |
| 6 | -23.633 | 1.316 | air |  |
| 7 | 23.633 | 2.825 | 1.492 / 60.5 | element 4 |
| 8 | 33.588 | 0.659 | air |  |
| 9 | -17.417 | 3.946 | 1.585 / 29.3 | element 5 |
| 10 | -25.489 | 0.077 | air |  |
| 11 | -30.987 | 4.831 | 1.64 / 60.09 | element 6 |
| 12 | -24.183 | 189.217966 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.003 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1 |  | 0.5 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- An image height Y of 81 mm. The focal lengths of the second and third elements are -114.710 and
  148.2 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that the lens is symmetrical with respect to the aperture stop. The middle of
  the space is taken.
- This is the lens at 20 °C and 65% humidity.
- The patent does not print the object distance. The lens is symmetrical, so it is taken at a
  magnification of -1.
