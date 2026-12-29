# Microscope objective, 12 elements, 190.11 mm, NA 0.022

- lens: US12585098B2/embodiment-1
- source: US12585098B2
- example: Embodiment 1
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 190.11
- numerical_aperture: 0.022
- half_field_deg: 3.63
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Microscope
objective lens". It has 12 elements with spherical surfaces only. The focal length is 190.11 mm, the
numerical aperture on the side of the specimen 0.022.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.3648.
- Half field: 3.63 degrees.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.408 | 1.904 | 1.497 / 81.605 | element 1 |
| 2 | -185.888 | 0.25 | air |  |
| 3 | 31.455 | 1.616 | 1.497 / 81.605 | element 2 |
| 4 | -45.872 | 0.724 | air |  |
| 5 | -37.557 | 1 | 1.816 / 46.549 | element 3 |
| 6 | 32.202 | 2.141 | air |  |
| 7 | infinity | 16.071 | air | stop |
| 8 | 18.06 | 1 | 1.816 / 46.549 | element 4 |
| 9 | 9.643 | 0.413 | air |  |
| 10 | 9.078 | 2.282 | 1.6201 / 36.431 | element 5 |
| 11 | -17.885 | 0.577 | air |  |
| 12 | -14.166 | 1 | 1.816 / 46.549 | element 6 |
| 13 | 21.012 | 28.541 | air |  |
| 14 | -653.789 | 1 | 1.816 / 46.549 | element 7 |
| 15 | 91.813 | 5.531 | air |  |
| 16 | -10.968 | 1 | 1.816 / 46.549 | element 8 |
| 17 | 89.43 | 0.331 | air |  |
| 18 | 69.125 | 3.458 | 1.4378 / 94.523 | element 9 |
| 19 | -22.961 | 0.25 | air |  |
| 20 | -34854.075 | 1 | 1.816 / 46.549 | element 10 |
| 21 | 68.065 | 0.811 | air |  |
| 22 | 114.563 | 6.687 | 1.5046 / 64.721 | element 11 |
| 23 | -16.448 | 0.25 | air |  |
| 24 | -400 | 3.349 | 1.6201 / 36.431 | element 12 |
| 25 | -34.457 | 21 | air | to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 190.108 | mm | 0.76 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 21 | mm | 0.095 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field of view of 7.26 degrees in the diagonal and an image height of
  12.
