# Document scanner lens, 3 elements, 100 mm, f/4.3

- lens: US6111704A/example-3
- source: US6111704A
- example: Table 3 in text.md
- type: document scanner lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 4.3
- half_field_deg: 14.8
- magnification: -0.1102
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of three single glasses that images a document on a line sensor, 0.1102
times its size, by Fuji Photo Optical Co., Ltd.. The stop lies right behind the last lens, which
keeps the lens small.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 993.391 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43 | 21.87 | 1.7762 / 49.6 | element 1 |
| 2 | 88.54 | 3.9 | air |  |
| 3 | -83.48 | 4.18 | 1.7231 / 29.5 | element 2 |
| 4 | 37.42 | 3.03 | air |  |
| 5 | 63.53 | 15.18 | 1.8108 / 40.9 | element 3 |
| 6 | -63.53 | 2.28 | air |  |
| 7 | infinity | 83.2628 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed for a focal length of 100 mm.
- The patent prints the magnification, not the distances. Object and image distance here are the
  ones that give it. A cover glass is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
