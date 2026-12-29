# Microscope objective, 13 elements, 7.194 mm, NA 1.05

- lens: US7869132B2/table-7
- source: US7869132B2
- example: Table 7
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.194
- numerical_aperture: 1.05
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Immersion microscope objective and
laser scanning microscope system using same". It has 13 elements with spherical surfaces only. The
focal length is 7.194 mm, the numerical aperture on the side of the specimen 1.05. The printed
magnification is 25. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.107.
- Field: image heights up to 0.36.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.9715 | 3.8 | 1.673 / 38.15 | element 1, patent surface 20 |
| 2 | -74.4613 | 7.1445 | air | patent surface 19 |
| 3 | 23.2465 | 2.2 | 1.6134 / 44.27 | element 2, patent surface 18 |
| 4 | 9.2881 | 4.1814 | air | patent surface 17 |
| 5 | -6.1579 | 2.1621 | 1.741 / 52.64 | element 3, patent surface 16 |
| 6 | 33.5963 | 10.2751 | 1.497 / 81.14 | element 4, patent surface 15 |
| 7 | -10.0655 | 0.9043 | air | patent surface 14 |
| 8 | 26.8938 | 1.9 | 1.741 / 52.64 | element 5, patent surface 13 |
| 9 | 11.0022 | 9.8737 | 1.43875 / 94.97 | element 6, patent surface 12 |
| 10 | -13.6682 | 1.9 | 1.6134 / 44.27 | element 7, patent surface 11 |
| 11 | -54.4017 | 0.6008 | air | patent surface 10 |
| 12 | 19.0013 | 5.3738 | 1.43875 / 94.93 | element 8, patent surface 9 |
| 13 | infinity | 2.1 | 1.673 / 38.15 | element 9, patent surface 8 |
| 14 | 13.6493 | 7.9915 | 1.497 / 81.14 | element 10, patent surface 7 |
| 15 | -33.8822 | 0.3797 | air | patent surface 6 |
| 16 | 17.9499 | 5 | 1.56907 / 71.3 | element 11, patent surface 5 |
| 17 | -74.2279 | 0.8371 | air | patent surface 4 |
| 18 | 7.0187 | 6.3714 | 1.7725 / 49.6 | element 12, patent surface 3 |
| 19 | 5.2326 | 0.92 | 1.45852 / 67.83 | element 13, patent surface 2 |
| 20 | infinity | 1.7506 | 1.33422 / 55.89 | patent surface 1, water, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.194006 | mm | 0.0288 | printed | table or the text next to it |

## Printed but not compared

- Distance of 1.7506 after the last surface: the paraxial focus is at 2.1941. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 25: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The specimen is a medium of index 1.36, 0.3 mm thick, in the patent. It is not part of the table
  here.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 9. The focal lengths of the
  imaging lens and of the objective give a magnification of 25, and the light is traced backwards
  here. The plots of embodiment 6 have the height of 0.36 itself.
