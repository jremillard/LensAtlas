# Microscope objective, 4 elements, 115.8 mm, NA 0.048

- lens: US12591110B2/embodiment-3
- source: US12591110B2
- example: Embodiment 3
- type: microscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 115.8
- numerical_aperture: 0.048
- half_field_deg: 2.965
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by AAC Raytech Optics (Changzhou) Co., Ltd. from the patent "Microscope
objective lens". It has 4 elements with spherical surfaces only. The focal length is 115.8 mm, the
numerical aperture on the side of the specimen 0.048.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.117.
- Half field: 2.965 degrees.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.01 | air | stop |
| 2 | 25.257 | 2.623 | 1.4378 / 94.52 | element 1 |
| 3 | -25.257 | 0.906 | air |  |
| 4 | -23.395 | 2.697 | 1.6921 / 54.54 | element 2 |
| 5 | -46.851 | 24.155 | air |  |
| 6 | -84.223 | 3.378 | 1.5182 / 58.95 | element 3 |
| 7 | 14.061 | 28.886 | air |  |
| 8 | 124.534 | 11.612 | 1.497 / 81.61 | element 4 |
| 9 | -31.134 | 34.878 | air | to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 115.8 | mm | 0.463 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 34.878 | mm | 0.14 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- These are the values of the third embodiment. The patent repeats them by mistake in the table of
  the fourth, and that copy is complete.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field of view of 5.93 degrees in the diagonal and an image height of 6.
