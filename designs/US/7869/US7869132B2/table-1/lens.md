# Microscope objective, 13 elements, 7.1838 mm, NA 1.05

- lens: US7869132B2/table-1
- source: US7869132B2
- example: Table 1
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.1838
- numerical_aperture: 1.05
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Immersion microscope objective and
laser scanning microscope system using same". It has 13 elements with spherical surfaces only. The
focal length is 7.1838 mm, the numerical aperture on the side of the specimen 1.05. The printed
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.086.
- Field: image heights up to 0.36.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.2826 | 2.8 | 1.673 / 38.15 | element 1, patent surface 20 |
| 2 | 18.6412 | 8.2967 | air | patent surface 19 |
| 3 | 15.3052 | 2.2 | 1.6134 / 44.27 | element 2, patent surface 18 |
| 4 | 8.0008 | 5.7728 | air | patent surface 17 |
| 5 | -6.0773 | 2.1621 | 1.741 / 52.64 | element 3, patent surface 16 |
| 6 | -35.2043 | 10.0246 | 1.497 / 81.14 | element 4, patent surface 15 |
| 7 | -10.9415 | 0.27 | air | patent surface 14 |
| 8 | 21.88 | 1.9 | 1.741 / 52.64 | element 5, patent surface 13 |
| 9 | 12.6287 | 9.6635 | 1.43875 / 94.97 | element 6, patent surface 12 |
| 10 | -13.7154 | 1.9 | 1.673 / 38.15 | element 7, patent surface 11 |
| 11 | -43.9925 | 0.5919 | air | patent surface 10 |
| 12 | 17.894 | 9 | 1.43875 / 94.93 | element 8, patent surface 9 |
| 13 | -15.1716 | 1.9 | 1.673 / 38.15 | element 9, patent surface 8 |
| 14 | -126.6562 | 4 | 1.497 / 81.14 | element 10, patent surface 7 |
| 15 | -24.2042 | 1.1825 | air | patent surface 6 |
| 16 | 13.6341 | 3.6 | 1.56907 / 71.3 | element 11, patent surface 5 |
| 17 | 36.5263 | 0.477 | air | patent surface 4 |
| 18 | 6.8605 | 5.7088 | 1.7725 / 49.6 | element 12, patent surface 3 |
| 19 | 5.9903 | 1.15 | 1.45852 / 67.83 | element 13, patent surface 2 |
| 20 | infinity | 1.7293 | 1.33422 / 55.89 | patent surface 1, water, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.1838 | mm | 0.0287 | printed | table or the text next to it |

## Printed but not compared

- Distance of 1.7293 after the last surface: the paraxial focus is at 2.1757. The specimen of the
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
