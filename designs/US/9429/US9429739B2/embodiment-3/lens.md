# Wide-angle lens, 6 elements, 2.402 mm

- lens: US9429739B2/embodiment-3
- source: US9429739B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.402
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly".
It has 6 elements with spherical surfaces only. The focal length is 2.402 mm, with a half field of
75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter 0.726.
- Half field: 75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10 | 0.7 | 1.79 / 54.32 | element 1 |
| 2 | 2.98 | 2.04 | air |  |
| 3 | 5.336 | 0.6 | 2.05 / 46 | element 2 |
| 4 | 2.98 | 3.477516 | air |  |
| 5 | -14.021 | 1.4 | 1.8366 / 25.2 | element 3 |
| 6 | -5.154 | 0.18765 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | infinity | 2.996662 | air |  |
| 9 | 871.324 | 1.4 | 1.6088 / 70.84 | element 4 |
| 10 | -7.966 | 0.1 | air |  |
| 11 | 12.661 | 0.6 | 1.9467 / 22.32 | element 5 |
| 12 | 4.069 | 4.3 | 1.7696 / 65.29 | element 6 |
| 13 | -16.77 | 4 | air |  |
| 14 | infinity | 0.75 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4025 | mm | 0.00961 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
- The patent has two stops (surfaces 7 and 8); the first stop ST31 on surface 7 is taken as the
  aperture stop.
- Aperture: the plots of the patent are labelled with half of this pupil diameter.
