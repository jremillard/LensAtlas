# Projection lens, 5 elements, 1 mm, f/5.6

- lens: US4790638A/table-3
- source: US4790638A
- example: Table 3, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Minolta Camera Kabushiki Kaisha from the patent "Lens system for projecting
images of microfilm". It has 5 elements with spherical surfaces only. The focal length is 1 mm at
f/5.6, with a half field of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 0.208 | 0.07 | 1.51112 / 60.49 | element 1 |
| 3 | 1.631 | 0.012 | air |  |
| 4 | -0.944 | 0.117 | 1.76182 / 26.55 | element 2 |
| 5 | -1.888 | 0.061 | air |  |
| 6 | 0.89 | 0.07 | 1.61762 / 52.7 | element 3 |
| 7 | -0.89 | 0.053 | air |  |
| 8 | -0.158 | 0.027 | 1.7569 / 29.69 | element 4 |
| 9 | 2.233 | 0.134 | air |  |
| 10 | 2.014 | 0.14 | 1.7545 / 32.83 | element 5 |
| 11 | -0.586 | 0.287974 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: surface 1 is the plane, 0.0 in front of the first lens, that the table puts first; the
  claims have an aperture stop at the front.
- The table ends with a glass plate, 0.075 thick (index 1.5168, Abbe number 64.12), between surface
  11 and the image. The distance to it is not printed, so it is left out here.
