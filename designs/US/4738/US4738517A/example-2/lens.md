# Copying lens, 8 elements, 100 mm, f/10

- lens: US4738517A/example-2
- source: US4738517A
- example: Example 2, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 10
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A copying lens by Ricoh Company, Ltd. from the patent "Copying lens with a wide angle of view". It
has 8 elements with spherical surfaces only. The focal length is 100 mm at f/10, with a half field
of 41.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 176.4264 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.378 | 4.928 | 1.741 / 52.7 | element 1 |
| 2 | 26.359 | 0.068 | air |  |
| 3 | 17.241 | 2 | 1.69895 / 30.1 | element 2 |
| 4 | 13.834 | 5.216 | air |  |
| 5 | 96.444 | 2.354 | 1.4645 / 66 | element 3 |
| 6 | -89.888 | 2.705 | 1.62374 / 47.1 | element 4 |
| 7 | 481.816 | 2.899 | air |  |
| 8 | infinity | 2.899 | air | stop |
| 9 | -481.816 | 2.705 | 1.62374 / 47.1 | element 5 |
| 10 | 89.888 | 2.354 | 1.4645 / 66 | element 6 |
| 11 | -96.444 | 5.216 | air |  |
| 12 | -13.834 | 2 | 1.69895 / 30.1 | element 7 |
| 13 | -17.241 | 0.068 | air |  |
| 14 | -26.359 | 4.928 | 1.741 / 52.7 | element 8 |
| 15 | -20.378 | 179.025907 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- An image height Y of 177 mm, magnifications from 0.5 to 1.414, a focal length of 199.22 for the
  first two and 561.64 for the next two elements.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The original lies on a glass plate, 5.0 mm thick (index 1.51633, Abbe number 64.1), whose back
  surface is 173.129 in front of surface 1. The object distance given here is 173.129 + 5/1.51633,
  which gives the same paraxial image without the glass.
