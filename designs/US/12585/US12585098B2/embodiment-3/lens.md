# Microscope objective, 12 elements, 190 mm, NA 0.028

- lens: US12585098B2/embodiment-3
- source: US12585098B2
- example: Embodiment 3
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 190
- numerical_aperture: 0.028
- half_field_deg: 3.63
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Microscope
objective lens". It has 12 elements with spherical surfaces only. The focal length is 190 mm, the
numerical aperture on the side of the specimen 0.028.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10.64.
- Half field: 3.63 degrees.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.132 | 2.19 | 1.5168 / 64.199 | element 1 |
| 2 | -400 | 0.262 | air |  |
| 3 | 25.904 | 1.88 | 1.5891 / 61.254 | element 2 |
| 4 | -88.266 | 0.965 | air |  |
| 5 | -54.987 | 1.015 | 1.834 / 37.211 | element 3 |
| 6 | 26.302 | 1.049 | air |  |
| 7 | infinity | 17.464 | air | stop |
| 8 | -37.903 | 1.166 | 1.804 / 46.574 | element 4 |
| 9 | 26.687 | 0.867 | air |  |
| 10 | 37.518 | 2.661 | 1.6201 / 36.431 | element 5 |
| 11 | -9.631 | 0.533 | air |  |
| 12 | -9.04 | 1 | 1.816 / 46.549 | element 6 |
| 13 | -20.221 | 20.73 | air |  |
| 14 | 37.898 | 1.188 | 1.816 / 46.549 | element 7 |
| 15 | 18.221 | 12.168 | air |  |
| 16 | -22.542 | 1.057 | 1.816 / 46.549 | element 8 |
| 17 | 300.598 | 3.096 | air |  |
| 18 | 22.23 | 1.444 | 1.4378 / 94.523 | element 9 |
| 19 | 26.593 | 1.751 | air |  |
| 20 | 45.138 | 1.017 | 1.9538 / 32.309 | element 10 |
| 21 | 28.773 | 1.656 | air |  |
| 22 | 45.982 | 6.409 | 1.5174 / 52.149 | element 11 |
| 23 | -22.863 | 0.304 | air |  |
| 24 | -97.256 | 2.865 | 1.6201 / 36.431 | element 12 |
| 25 | -33.202 | 21 | air | to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 189.998 | mm | 0.76 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 21 | mm | 0.095 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field of view of 7.26 degrees in the diagonal and an image height of
  12.
