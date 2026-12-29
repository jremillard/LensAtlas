# Microscope objective, 5 elements, 133.2 mm, NA 0.06

- lens: US12724254B2/embodiment-1
- source: US12724254B2
- example: Embodiment 1
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 133.2
- numerical_aperture: 0.06
- half_field_deg: 4.51
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Microscope objective".
It has 5 elements with spherical surfaces only. The focal length is 133.2 mm, the numerical aperture
on the side of the specimen 0.06.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.984.
- Half field: 4.51 degrees.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 18.189 | 5.02 | 1.4378 / 94.52 | element 1 |
| 3 | -27.749 | 1.11 | air |  |
| 4 | -25.439 | 1 | 1.7292 / 54.67 | element 2 |
| 5 | -100.395 | 23.07 | air |  |
| 6 | -80.931 | 1.34 | 1.6477 / 33.84 | element 3 |
| 7 | -34.573 | 2.03 | air |  |
| 8 | -13.703 | 1 | 1.7725 / 49.61 | element 4 |
| 9 | 896.557 | 36.11 | air |  |
| 10 | 58.456 | 2.95 | 1.7433 / 49.24 | element 5 |
| 11 | -148.914 | 24.918 | air | to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 133.197 | mm | 0.533 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 24.918 | mm | 0.0997 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field of view of 9.02 degrees in the diagonal and an image height of
  10.5.
