# Camera lens, 6 elements, 54.4 mm, f/4.5

- lens: US5959785A/table-1
- source: US5959785A
- example: Table 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 54.4
- f_number: 4.5
- half_field_deg: 18.1
- magnification: -0.189
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Achromatic lens system
including a diffraction lens". It has 6 elements with spherical surfaces only. The focal length is
54.4 mm at f/4.5, with a half field of 18.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 310.836 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.268 | 4.38 | 1.70557 / 41 | element 1 |
| 2 | 55.103 | 3.52 | air |  |
| 3 | 16.37 | 3.33 | 1.77621 / 49.3 | element 2 |
| 4 | 61.435 | 1 | 1.67158 / 32.8 | element 3 |
| 5 | 11.559 | 6.53 | air |  |
| 6 | infinity | 1 | air |  |
| 7 | 620.175 | 0 | air |  |
| 8 | infinity | 7.77 | air | stop in the patent, stop |
| 9 | -12.43 | 1 | 1.62409 / 36 | 8 in the patent, element 4 |
| 10 | -66.672 | 3.43 | 1.77621 / 49.3 | 9 in the patent, element 5 |
| 11 | -16.408 | 4.44 | air | 10 in the patent |
| 12 | -183.577 | 7.38 | 1.74795 / 44.5 | 11 in the patent, element 6 |
| 13 | -41.054 | 37.666 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.4 | mm | 0.218 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.189, like the distance of the
  image.
