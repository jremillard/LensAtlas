# Camera lens, 11 elements, 16.125 mm, f/1.83

- lens: US11092788B2/example-6
- source: US11092788B2
- example: Example 6, TABLE-US-00017 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.125
- f_number: 1.83
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 16.125 mm at f/1.83, with a half field
of 30.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.73167 | 1 | 2.001 / 29.13 | element 1 |
| 2 | 14.49563 | 3.746 | air |  |
| 3 | -444.18784 | 1 | 1.92286 / 18.9 | element 2 |
| 4 | 22.27688 | 2.898 | air |  |
| 5 | -68.22033 | 1 | 1.84666 / 23.78 | element 3 |
| 6 | 41.16228 | 4.784 | 1.95906 / 17.47 | element 4 |
| 7 | -63.84512 | 0.2 | air |  |
| 8 | 30.29153 | 4.5 | 1.90366 / 31.34 | element 5 |
| 9 | -44.872 | 12.577 | air |  |
| 10 | infinity | 5.585 | air |  |
| 11 | -10.86889 | 1 | 1.7847 / 26.29 | element 6, stop |
| 12 | -2227.17791 | 0.895 | air |  |
| 13 | -39.58728 | 3 | 1.72916 / 54.68 | element 7 |
| 14 | -16.88509 | 0.5 | air |  |
| 15 | 293.7604 | 4.17 | 1.6516 / 58.55 | element 8 |
| 16 | -18.63663 | 0.2 | air |  |
| 17 | 72.55738 | 0.8 | 1.90043 / 37.37 | element 9 |
| 18 | 21.44585 | 4.909 | 1.497 / 81.54 | element 10 |
| 19 | -52.38429 | 0.3 | air |  |
| 20 | 27.6869 | 3 | 1.7859 / 44.2 | element 11 |
| 21 | 77.72216 | 10 | air |  |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | 11.568 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.125 | mm | 0.0645 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 22.227 | mm | 0.0889 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.5 deg | 9.2 | mm | 0.184 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
