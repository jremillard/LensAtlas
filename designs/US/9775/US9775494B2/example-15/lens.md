# Wide-angle lens, 4 elements, 1 mm, f/3.57

- lens: US9775494B2/example-15
- source: US9775494B2
- example: Example 15, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.57
- half_field_deg: 59.74
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Oblique-viewing objective optical system
and endoscope for oblique viewing using the same". It has 4 elements with spherical surfaces only.
The focal length is 1 mm at f/3.57, with a half field of 59.74 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.74 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6803 | 1.883 / 40.76 | element 1 |
| 2 | 1.5386 | 1.1825 | air |  |
| 3 | infinity | 0.6803 | 1.51633 / 64.14 |  |
| 4 | infinity | 0.068 | air |  |
| 5 | infinity | 3.9405 | 1.883 / 40.76 |  |
| 6 | infinity | 0 | air |  |
| 7 | infinity | 0.3052 | air | stop |
| 8 | 5.2193 | 1.3688 | 1.7725 / 49.6 | element 2 |
| 9 | -4.3467 | 0.102 | air |  |
| 10 | infinity | 1.0204 | 1.521 / 65.13 |  |
| 11 | infinity | 0.1361 | air |  |
| 12 | 2.5755 | 1.6909 | 1.58913 / 61.14 | element 3 |
| 13 | -2.0613 | 0.5201 | 1.95906 / 17.47 | element 4 |
| 14 | -13.8236 | 0.6296 | air |  |
| 15 | infinity | 0.5952 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.017 | 1.513 / 64 |  |
| 17 | infinity | 0.6803 | 1.61062 / 50.49 |  |
| 18 | infinity | -0.039718 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.74 deg | 0.881 | mm | 0.0176 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
