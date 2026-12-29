# Microscope objective, 6 elements, 42.501 mm, NA 0.12

- lens: US12613402B2/embodiment-3
- source: US12613402B2
- example: Embodiment 3
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 42.501
- numerical_aperture: 0.12
- half_field_deg: 3.24
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Microscope objective
lens". It has 6 elements with spherical surfaces only. The focal length is 42.501 mm, the numerical
aperture on the side of the specimen 0.12.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10.2.
- Half field: 3.24 degrees.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 8.387 | air | stop |
| 2 | 28.577 | 3.709 | 1.6584 / 50.852 | element 1 |
| 3 | -59.781 | 1.745 | air |  |
| 4 | -14.931 | 1.498 | 1.5168 / 64.199 | element 2 |
| 5 | 14.904 | 3.036 | air |  |
| 6 | -1355.818 | 6.079 | 1.497 / 81.605 | element 3 |
| 7 | -10.859 | 0.647 | air |  |
| 8 | 85.315 | 3.53 | 1.497 / 81.605 | element 4 |
| 9 | -22.999 | 1.655 | air |  |
| 10 | -11.352 | 1.499 | 1.7433 / 49.222 | element 5 |
| 11 | 57.167 | 3.054 | air |  |
| 12 | 66.871 | 5.137 | 1.497 / 81.605 | element 6 |
| 13 | -13.38 | 45.207 | air | to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 42.501 | mm | 0.17 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 45.207 | mm | 0.181 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field of view of 6.48 degrees in the diagonal and an image height of
  2.4.
