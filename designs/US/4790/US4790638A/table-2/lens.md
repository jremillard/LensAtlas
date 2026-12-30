# Projection lens, 5 elements, 1 mm, f/4

- lens: US4790638A/table-2
- source: US4790638A
- example: Table 2 in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: AI

## Description

A microfilm projection lens by Minolta Camera Kabushiki Kaisha from the patent "Lens system for
projecting images of microfilm". It has 5 single elements with spherical surfaces and its stop in
front. The table is for a focal length of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 0.209 | 0.055 | 1.5168 / 64.12 | element 1 |
| 3 | 1.5 | 0.019 | air |  |
| 4 | -1.121 | 0.174 | 1.78472 / 25.75 | element 2 |
| 5 | -1.691 | 0.048 | air |  |
| 6 | 0.81 | 0.057 | 1.57135 / 52.85 | element 3 |
| 7 | -1.048 | 0.047 | air |  |
| 8 | -0.164 | 0.018 | 1.7545 / 32.83 | element 4 |
| 9 | 6.439 | 0.137 | air |  |
| 10 | 1.369 | 0.128 | 1.7545 / 32.83 | element 5 |
| 11 | -1.102 | 0.2644566 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.012 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length of 1 is the scale of the tables; the conditions of the patent divide every length
  by f.
- The table ends with a glass plate, 0.075 thick (index 1.5168, Abbe number 64.12), which stands for
  the prism between surface 11 and the image. The distance to it is not printed, so it is left out
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
