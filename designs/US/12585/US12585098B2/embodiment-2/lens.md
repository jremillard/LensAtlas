# Microscope objective, 12 elements, 190 mm, NA 0.025

- lens: US12585098B2/embodiment-2
- source: US12585098B2
- example: Embodiment 2
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 190
- numerical_aperture: 0.025
- half_field_deg: 3.63
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Microscope
objective lens". It has 12 elements with spherical surfaces only. The focal length is 190 mm, the
numerical aperture on the side of the specimen 0.025.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.5.
- Half field: 3.63 degrees.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.579 | 2.175 | 1.497 / 81.605 | element 1 |
| 2 | -255.11 | 0.25 | air |  |
| 3 | 34.675 | 1.788 | 1.497 / 81.605 | element 2 |
| 4 | -37.361 | 0.801 | air |  |
| 5 | -31.214 | 1 | 1.816 / 46.549 | element 3 |
| 6 | 40.589 | 1.868 | air |  |
| 7 | infinity | 14.943 | air | stop |
| 8 | -41.147 | 1 | 1.816 / 46.549 | element 4 |
| 9 | 18.33 | 0.529 | air |  |
| 10 | 20.663 | 2.43 | 1.6201 / 36.431 | element 5 |
| 11 | -9.202 | 0.54 | air |  |
| 12 | -8.51 | 1 | 1.816 / 46.549 | element 6 |
| 13 | -20.929 | 24.793 | air |  |
| 14 | 19.82 | 1 | 1.816 / 46.549 | element 7 |
| 15 | 12.108 | 7.735 | air |  |
| 16 | -16.461 | 1 | 1.816 / 46.549 | element 8 |
| 17 | 147.48 | 2.548 | air |  |
| 18 | 27.444 | 2.509 | 1.4378 / 94.523 | element 9 |
| 19 | 111.858 | 0.25 | air |  |
| 20 | 77.849 | 1 | 1.816 / 46.549 | element 10 |
| 21 | 31.795 | 1.619 | air |  |
| 22 | 76.185 | 7.139 | 1.5046 / 64.721 | element 11 |
| 23 | -16.93 | 0.25 | air |  |
| 24 | -400 | 2.871 | 1.6201 / 36.431 | element 12 |
| 25 | -42.15 | 21 | air | to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 190 | mm | 0.76 | printed | Table 4, f |
| bf | paraxial focus from the last surface of the table |  | 21 | mm | 0.095 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field of view of 7.26 degrees in the diagonal and an image height of
  12.
