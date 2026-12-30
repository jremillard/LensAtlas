# Document scanner lens, 3 elements, 100 mm, f/5

- lens: US6111704A/example-1
- source: US6111704A
- example: Table 1 in text.md
- type: document scanner lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5
- half_field_deg: 20
- magnification: -0.1106
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of three single glasses that images a document on a line sensor, 0.1106
times its size, by Fuji Photo Optical Co., Ltd.. The stop lies right behind the last lens, which
keeps the lens small.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 999.176 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.89 | 12 | 1.883 / 40.7 | element 1 |
| 2 | 42.13 | 2.65 | air |  |
| 3 | -76.82 | 1.88 | 1.7847 / 25.7 | element 2 |
| 4 | 32.56 | 1.77 | air |  |
| 5 | 53.61 | 10.54 | 1.834 / 37.2 | element 3 |
| 6 | -53.61 | -0.23 | air |  |
| 7 | infinity | 93.9982 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed for a focal length of 100 mm.
- The patent prints the magnification, not the distances. Object and image distance here are the
  ones that give it. A cover glass is not printed.
- Radius 5 is printed as "53.6.1". It is taken as 53.61, the mirror image of radius 6.
- The stop lies 0.23 mm in front of the last lens vertex, inside the bulge of the last lens, so its
  distance is negative.
- The table was read by an AI from the text of the patent and traced before it was taken.
