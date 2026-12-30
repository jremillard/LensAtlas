# Projection lens, 5 elements, 1 mm, f/4

- lens: US4790638A/table-5
- source: US4790638A
- example: Table 5 in text.md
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
| 2 | 0.215 | 0.069 | 1.4952 / 79.74 | element 1 |
| 3 | 93.103 | 0.019 | air |  |
| 4 | -0.815 | 0.06 | 1.78472 / 25.75 | element 2 |
| 5 | -2.992 | 0.108 | air |  |
| 6 | 0.711 | 0.083 | 1.721 / 33.4 | element 3 |
| 7 | -1.295 | 0.047 | air |  |
| 8 | -0.167 | 0.025 | 1.834 / 37.05 | element 4 |
| 9 | 5.144 | 0.138 | air |  |
| 10 | 0.978 | 0.085 | 1.67339 / 29.25 | element 5 |
| 11 | -0.969 | 0.2497344 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.012 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 1.009. The radii have only three decimals; an error of half a unit
  in r8 = -0.167 changes the focal length by about 0.4 percent.
- The focal length of 1 is the scale of the tables; the conditions of the patent divide every length
  by f.
- The table ends with a glass plate, 0.075 thick (index 1.5168, Abbe number 64.12), which stands for
  the prism between surface 11 and the image. The distance to it is not printed, so it is left out
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
