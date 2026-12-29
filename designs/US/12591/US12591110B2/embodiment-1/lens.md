# Microscope objective, 4 elements, 99.995 mm, NA 0.055

- lens: US12591110B2/embodiment-1
- source: US12591110B2
- example: Embodiment 1
- type: microscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.995
- numerical_aperture: 0.055
- half_field_deg: 3.43
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by AAC Raytech Optics (Changzhou) Co., Ltd. from the patent "Microscope
objective lens". It has 4 elements with spherical surfaces only. The focal length is 99.995 mm, the
numerical aperture on the side of the specimen 0.055.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10.999.
- Half field: 3.43 degrees.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.01 | air | stop |
| 2 | 22.271 | 2.86 | 1.4378 / 94.52 | element 1 |
| 3 | -22.271 | 1.15 | air |  |
| 4 | -20.332 | 3 | 1.6921 / 54.54 | element 2 |
| 5 | -42.808 | 21.09 | air |  |
| 6 | -61.548 | 4.47 | 1.5182 / 58.95 | element 3 |
| 7 | 13.183 | 27.85 | air |  |
| 8 | 64.06 | 3 | 1.497 / 81.61 | element 4 |
| 9 | -31.371 | 29.073 | air | to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.995 | mm | 0.4 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 29.073 | mm | 0.116 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field of view of 6.86 degrees in the diagonal and an image height of 6.
