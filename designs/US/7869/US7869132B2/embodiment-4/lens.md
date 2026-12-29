# Microscope objective, 12 elements, 7.134 mm, NA 1.05

- lens: US7869132B2/embodiment-4
- source: US7869132B2
- example: Embodiment 4
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.134
- numerical_aperture: 1.05
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Immersion microscope objective and
laser scanning microscope system using same". It has 12 elements with spherical surfaces only. The
focal length is 7.134 mm, the numerical aperture on the side of the specimen 1.05. The printed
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 14.981.
- Field: image heights up to 0.36.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.7731 | 3 | 1.673 / 38.15 | element 1, patent surface 18 |
| 2 | 10.7329 | 14.8078 | air | patent surface 17 |
| 3 | -5.9115 | 2.2 | 1.741 / 52.64 | element 2, patent surface 16 |
| 4 | -160.6704 | 10.2209 | 1.497 / 81.14 | element 3, patent surface 15 |
| 5 | -10.6159 | 0.2701 | air | patent surface 14 |
| 6 | 24.7961 | 1.9 | 1.673 / 38.15 | element 4, patent surface 13 |
| 7 | 13.1562 | 9.5309 | 1.43875 / 94.97 | element 5, patent surface 12 |
| 8 | -14.9377 | 1.9 | 1.741 / 52.64 | element 6, patent surface 11 |
| 9 | -42.8888 | 0.5098 | air | patent surface 10 |
| 10 | 18.7485 | 9.7803 | 1.43875 / 94.93 | element 7, patent surface 9 |
| 11 | -13.2047 | 1.9 | 1.673 / 38.15 | element 8, patent surface 8 |
| 12 | -66.3182 | 5.2839 | 1.43875 / 94.93 | element 9, patent surface 7 |
| 13 | -19.6651 | 0.8915 | air | patent surface 6 |
| 14 | 11.5946 | 3.2799 | 1.56907 / 71.3 | element 10, patent surface 5 |
| 15 | 28.0186 | 0.3535 | air | patent surface 4 |
| 16 | 6.3534 | 4.4108 | 1.7725 / 49.6 | element 11, patent surface 3 |
| 17 | 6.0537 | 1.5 | 1.45847 / 67.72 | element 12, patent surface 2 |
| 18 | infinity | 1.8048 | 1.33422 / 55.89 | patent surface 1, water, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.134036 | mm | 0.0285 | printed | table or the text next to it |

## Printed but not compared

- Distance of 1.8048 after the last surface: the paraxial focus is at 2.264. The specimen of the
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
