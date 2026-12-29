# Microscope objective, 6 elements, 42.248 mm, NA 0.13

- lens: US12613402B2/embodiment-2
- source: US12613402B2
- example: Embodiment 2
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 42.248
- numerical_aperture: 0.13
- half_field_deg: 3.26
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Microscope objective
lens". It has 6 elements with spherical surfaces only. The focal length is 42.248 mm, the numerical
aperture on the side of the specimen 0.13.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10.984.
- Half field: 3.26 degrees.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.942 | air | stop |
| 2 | 111.134 | 6.933 | 1.6584 / 50.852 | element 1 |
| 3 | -23.684 | 1.13 | air |  |
| 4 | -13.163 | 2.596 | 1.5168 / 64.199 | element 2 |
| 5 | 23.478 | 1.6 | air |  |
| 6 | 176.91 | 9.596 | 1.497 / 81.605 | element 3 |
| 7 | -13.264 | 0.5 | air |  |
| 8 | 34.284 | 7.507 | 1.497 / 81.605 | element 4 |
| 9 | -25.308 | 1.642 | air |  |
| 10 | -15.462 | 9.103 | 1.7433 / 49.222 | element 5 |
| 11 | 14.871 | 2.362 | air |  |
| 12 | 22.161 | 10.997 | 1.497 / 81.605 | element 6 |
| 13 | -14.687 | 36.497 | air | to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 42.248 | mm | 0.169 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 36.497 | mm | 0.146 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field of view of 6.52 degrees in the diagonal and an image height of
  2.4.
