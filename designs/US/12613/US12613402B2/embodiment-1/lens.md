# Microscope objective, 6 elements, 40.014 mm, NA 0.14

- lens: US12613402B2/embodiment-1
- source: US12613402B2
- example: Embodiment 1
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40.014
- numerical_aperture: 0.14
- half_field_deg: 3.44
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Microscope objective
lens". It has 6 elements with spherical surfaces only. The focal length is 40.014 mm, the numerical
aperture on the side of the specimen 0.14.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.204.
- Half field: 3.44 degrees.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.46 | air | stop |
| 2 | 51.81 | 5.2 | 1.6584 / 50.852 | element 1 |
| 3 | -28.94 | 1.27 | air |  |
| 4 | -15.58 | 3.9 | 1.5168 / 64.199 | element 2 |
| 5 | 15.58 | 3.29 | air |  |
| 6 | 397.44 | 9.6 | 1.497 / 81.605 | element 3 |
| 7 | -12.82 | 0.5 | air |  |
| 8 | 29.44 | 4.87 | 1.497 / 81.605 | element 4 |
| 9 | -29.44 | 1.91 | air |  |
| 10 | -13.37 | 1.8 | 1.7433 / 49.222 | element 5 |
| 11 | 17.82 | 2.24 | air |  |
| 12 | 32.35 | 9.48 | 1.497 / 81.605 | element 6 |
| 13 | -12.82 | 42.98 | air | to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.014 | mm | 0.16 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 42.98 | mm | 0.172 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field of view of 6.88 degrees in the diagonal and an image height of
  2.4.
