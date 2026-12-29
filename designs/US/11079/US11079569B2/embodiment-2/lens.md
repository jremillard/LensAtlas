# Camera lens, 5 elements, 2.872 mm, f/2

- lens: US11079569B2/embodiment-2
- source: US11079569B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.872
- f_number: 2
- half_field_deg: 68.736
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly". It
has 5 elements with spherical surfaces only. The focal length is 2.872 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.736 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.363 | 0.641 | 1.74 / 55 | element 1 |
| 2 | 2.419 | 4.315 | air |  |
| 3 | infinity | -0.019 | air | stop |
| 4 | 26.779 | 2.423 | 1.77 / 49.6 | element 2 |
| 5 | -12.178 | 1.452 | air |  |
| 6 | -15.199 | 0.83 | 1.95 / 30.9 | element 3 |
| 7 | -6.411 | 0.099 | air |  |
| 8 | 6.984 | 2.504 | 1.62 / 63.4 | element 4 |
| 9 | -4.431 | 0.4 | 2.1 / 17 | element 5 |
| 10 | -11.72 | 4.53 | air |  |
| 11 | infinity | 0.4 | 1.52 / 54.5 |  |
| 12 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.872 | mm | 0.0115 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
