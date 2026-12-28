# Camera lens, 9 elements, 82.01 mm, f/2.06

- lens: US12831104B2/example-3
- source: US12831104B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.01
- f_number: 2.06
- half_field_deg: 14.48
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 9 elements with spherical surfaces only. The focal length
is 82.01 mm at f/2.06, with a half field of 14.48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.4845 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.5771 | 5.35 | 1.7725 / 49.6 | element 1 |
| 2 | 179.4303 | 0.1 | air |  |
| 3 | 40.3285 | 4.836 | 1.497 / 81.61 | element 2 |
| 4 | 129.0466 | 0.1 | air |  |
| 5 | 33.5684 | 6.218 | 1.456 / 91.37 | element 3 |
| 6 | -229.0734 | 1 | 1.9004 / 37.37 | element 4 |
| 7 | 29.9047 | 5.182 | air |  |
| 8 | infinity | 1.066 | air | stop |
| 9 | 88.7347 | 1 | 1.4875 / 70.23 | element 5 |
| 10 | 33.2383 | 17.056 | air |  |
| 11 | 40.9864 | 8.072 | 1.713 / 53.87 | element 6 |
| 12 | -66.9077 | 1.148 | air |  |
| 13 | 159.0319 | 1.157 | 1.5814 / 40.75 | element 7 |
| 14 | 37.2505 | 6.369 | air |  |
| 15 | 46.6687 | 2.874 | 1.859 / 22.73 | element 8 |
| 16 | 78.4005 | 7.093 | air |  |
| 17 | -26.554 | 3 | 1.9037 / 31.31 | element 9 |
| 18 | -63.6154 | 15.803 | air |  |
| 19 | infinity | 1.6 | 1.5168 / 63.88 |  |
| 20 | infinity | 0.994062 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.01 | mm | 0.328 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.4845 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
