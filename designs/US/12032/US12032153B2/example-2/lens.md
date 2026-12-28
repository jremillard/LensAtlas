# Wide-angle lens, 5 elements, 1 mm, f/4.58

- lens: US12032153B2/example-2
- source: US12032153B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4.58
- half_field_deg: 68.3
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system and
endoscope". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/4.58, with
a half field of 68.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at a distance of 11.9 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.358 | 1.88815 / 40.76 | element 1 |
| 2 | 0.8418 | 1.0696 | air |  |
| 3 | 4.3245 | 1.3426 | 1.88815 / 40.76 | element 2 |
| 4 | -2.4723 | 0.0448 | air |  |
| 5 | infinity | 0.0448 | air | stop |
| 6 | infinity | 0.5967 | 1.523 / 65.13 |  |
| 7 | infinity | 0.7107 | air |  |
| 8 | 5.0719 | 1.268 | 1.88815 / 40.76 | element 3 |
| 9 | -1.3779 | 0.4475 | 1.97189 / 17.47 | element 4 |
| 10 | -4.9503 | 0.6742 | air |  |
| 11 | 5.2211 | 0.895 | 1.51825 / 64.14 | element 5 |
| 12 | infinity | 0.0149 | 1.515 / 64 |  |
| 13 | infinity | 0.7459 | 1.6135 / 50.49 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 68.3 deg | 0.973 | mm | 0.0195 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: number of surfaces,
  object distance.
