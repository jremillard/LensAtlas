# Microscope objective, 16 elements, 1.2 mm, NA 0.6

- lens: US6069744A/example-6
- source: US6069744A
- example: Example 6
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.2
- numerical_aperture: 0.6
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscopic objective having a
long working distance". It has 16 elements with spherical surfaces only. The focal length is 1.2 mm,
the numerical aperture on the side of the specimen 0.6. The printed magnification is 150.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.44.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.6533 | 0.5 | 1.788 / 47.37 | element 1, patent surface 25 |
| 2 | 5.8863 | 2 | 1.78472 / 25.68 | element 2, patent surface 24 |
| 3 | -2.8474 | 0.5 | 1.6445 / 40.82 | element 3, patent surface 23 |
| 4 | 9.3403 | 5.3531 | air | patent surface 22 |
| 5 | -2.1023 | 2.1176 | 1.874 / 35.26 | element 4, patent surface 21 |
| 6 | -6 | 7.5471 | 1.76182 / 26.52 | element 5, patent surface 20 |
| 7 | -6.7305 | 1.7922 | air | patent surface 19 |
| 8 | -95.8225 | 0.9946 | 1.7185 / 33.52 | element 6, patent surface 18 |
| 9 | 8.4854 | 1.5023 | air | patent surface 17 |
| 10 | -319.9092 | 5.4 | 1.43875 / 94.99 | element 7, patent surface 16 |
| 11 | -5.9215 | 1.5 | 1.6134 / 43.84 | element 8, patent surface 15 |
| 12 | -16.1692 | 0.2 | air | patent surface 14 |
| 13 | 313.8411 | 6 | 1.43875 / 94.99 | element 9, patent surface 13 |
| 14 | -10.9328 | 0.2 | air | patent surface 12 |
| 15 | -39.4909 | 1.5 | 1.6134 / 43.84 | element 10, patent surface 11 |
| 16 | 14.6507 | 6.5 | 1.43875 / 94.99 | element 11, patent surface 10 |
| 17 | -29.5832 | 0.2 | air | patent surface 9 |
| 18 | 20.5622 | 7.1 | 1.43875 / 94.99 | element 12, patent surface 8 |
| 19 | -19.3544 | 2.2 | 1.6134 / 43.84 | element 13, patent surface 7 |
| 20 | 23.439 | 7.2 | 1.43875 / 94.99 | element 14, patent surface 6 |
| 21 | -21.7292 | 0.2 | air | patent surface 5 |
| 22 | 27.9035 | 2.7 | 1.834 / 37.16 | element 15, patent surface 4 |
| 23 | 52.0182 | 0.2 | air | patent surface 3 |
| 24 | 12.9167 | 3.3 | 1.834 / 37.16 | element 16, patent surface 2 |
| 25 | 27.2302 | 11.5 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 11.5 | mm | 0.051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 150: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.6 gives an RMS wavefront error of 0.057
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
