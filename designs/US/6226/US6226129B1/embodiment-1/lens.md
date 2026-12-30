# Projection lens, 10 elements, 70 mm

- lens: US6226129B1/embodiment-1
- source: US6226129B1
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.166667
- focal_length_mm: 70
- numerical_aperture: 0.169
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fuji Xerox Co., Ltd. from the patent "Imaging optical system and image forming
apparatus". It has 10 elements with spherical surfaces only. The focal length is 70 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 333.7126 from surface 1.
- Stop: surface 13.
- Aperture: numerical aperture 0.169.
- Fields, object height in mm, in y: 150.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.787 | 2.4 | 1.761818 / 26.209 | element 1 |
| 2 | 54.557 | 17.723 | air |  |
| 3 | 59.224 | 14.33 | 1.846663 / 23.7848 | element 2 |
| 4 | 371.522 | 0.1 | air |  |
| 5 | 44.512 | 8.415 | 1.846663 / 23.7848 | element 3 |
| 6 | 23.994 | 13.423 | air |  |
| 7 | 36756 | 20 | 1.487489 / 70.4412 | element 4 |
| 8 | 36.944 | 17.695 | air |  |
| 9 | 144.342 | 11.192 | 1.804199 / 46.5025 | element 5 |
| 10 | -42.186 | 0.1 | air |  |
| 11 | -58.948 | 3.549 | 1.58143 / 40.8876 | element 6 |
| 12 | 528.605 | 2.792 | air |  |
| 13 | infinity | 13.098 | air | stop |
| 14 | -55.313 | 8.041 | 1.846663 / 23.7848 | element 7 |
| 15 | 88.711 | 10.637 | 1.658435 / 50.8546 | element 8 |
| 16 | -54.793 | 0.1 | air |  |
| 17 | 453.429 | 6.406 | 1.804199 / 46.5025 | element 9 |
| 18 | -104.659 | 85.154 | air |  |
| 19 | 90.991 | 7.776 | 1.804199 / 46.5025 | element 10 |
| 20 | 445.776 | 41.494137 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: calculated from the printed magnification 6, -0.166667. The patent does not print
  the distance.
- The lens images an array of lasers onto a drum, six times larger. The table begins at the drum, so
  the light runs from the last surface to the first. Here the drum is the object: its height is the
  printed image height of 150 mm, and the magnification is -1/6. The numerical aperture is the one
  at the lasers.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
