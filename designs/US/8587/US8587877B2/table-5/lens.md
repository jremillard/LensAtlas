# Wide-angle lens, 10 elements, 8.007 mm, f/3.61

- lens: US8587877B2/table-5
- source: US8587877B2
- example: Table 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.007
- f_number: 3.61
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Panasonic Corporation from the patent "Imaging optical system, interchangeable
lens apparatus and camera system". It has 10 elements with spherical surfaces only. The focal length
is 8.007 mm at f/3.61, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.961 | 2 | 1.72916 / 54.7 | element 1 |
| 2 | 15.372 | 10.58 | air |  |
| 3 | infinity | 1.5 | 1.48749 / 70.4 | element 2 |
| 4 | 10.211 | 7.841 | air |  |
| 5 | -19.482 | 1 | 1.48749 / 70.4 | element 3 |
| 6 | 29.757 | 2.332 | 1.76182 / 26.6 | element 4 |
| 7 | -27.431 | 0.15 | air |  |
| 8 | 27.364 | 1.663 | 1.84666 / 23.8 | element 5 |
| 9 | -124.052 | 0.15 | air |  |
| 10 | 12.742 | 2.441 | 1.6398 / 34.6 | element 6 |
| 11 | -15.336 | 1.041 | 1.84666 / 23.8 | element 7 |
| 12 | 13.429 | 1.6 | air |  |
| 13 | infinity | 1.6 | air | stop |
| 14 | -298.95 | 0.6 | 1.84666 / 23.8 | element 8 |
| 15 | 11.806 | 3.182 | 1.618 / 63.4 | element 9 |
| 16 | -13.239 | 4.65 | air |  |
| 17 | 29.475 | 3.835 | 1.618 / 63.4 | element 10 |
| 18 | -33.359 | 15.421323 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.007 | mm | 0.032 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.423 | mm | 0.0617 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.0 deg | 10.829 | mm | 0.217 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 6.13028). The patent means something else, or the number was misread.
