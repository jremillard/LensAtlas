# Copying lens, 8 elements, 100 mm, f/10

- lens: US4738517A/example-1
- source: US4738517A
- example: Example 1, in text.md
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

- Object at a distance of 175.9654 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.546 | 4.847 | 1.741 / 52.7 | element 1 |
| 2 | 26.047 | 0.183 | air |  |
| 3 | 16.447 | 2.001 | 1.69895 / 30.1 | element 2 |
| 4 | 13.48 | 5.879 | air |  |
| 5 | 87.291 | 2.046 | 1.47069 / 67.4 | element 3 |
| 6 | -95.836 | 2.708 | 1.62374 / 47.1 | element 4 |
| 7 | 302.589 | 2.752 | air |  |
| 8 | infinity | 2.752 | air | stop |
| 9 | -302.589 | 2.708 | 1.62374 / 47.1 | element 5 |
| 10 | 95.836 | 2.046 | 1.47069 / 67.4 | element 6 |
| 11 | -87.291 | 5.879 | air |  |
| 12 | -13.48 | 2.001 | 1.69895 / 30.1 | element 7 |
| 13 | -16.447 | 0.183 | air |  |
| 14 | -26.047 | 4.847 | 1.741 / 52.7 | element 8 |
| 15 | -20.546 | 178.165748 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- An image height Y of 177 mm, magnifications from 0.5 to 1.414, a focal length of 198.18 for the
  first two and 563.58 for the next two elements.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The original lies on a glass plate, 5.0 mm thick (index 1.51633, Abbe number 64.1), whose back
  surface is 172.668 in front of surface 1. The object distance given here is 172.668 + 5/1.51633,
  which gives the same paraxial image without the glass.
