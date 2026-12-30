# Reproduction lens, 6 elements, 1 mm, f/3.8

- lens: US4464024A/example-2
- source: US4464024A
- example: Example 2, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.8
- half_field_deg: 22
- magnification: -0.04348
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Optical system for microfilm". It has 6
elements with spherical surfaces only. The focal length is 1 mm at f/3.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 23.8345 from surface 1.
- Stop: 0.0042 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.48399 | 0.0783 | 1.66755 / 41.9 | element 1 |
| 2 | -2.63178 | 0.0456 | air |  |
| 3 | -0.70558 | 0.0361 | 1.69895 / 30.1 | element 2 |
| 4 | 0.53163 | 0.111 | air |  |
| 5 | -1.14783 | 0.1254 | 1.7725 / 49.6 | element 3 |
| 6 | -0.52277 | 0.0053 | air |  |
| 7 | 1.18547 | 0.1502 | 1.7725 / 49.6 | element 4 |
| 8 | -0.59792 | 0.0494 | 1.62004 / 36.3 | element 5 |
| 9 | -11.56119 | 0.138 | air |  |
| 10 | 2.64809 | 0.0494 | 1.57501 / 41.5 | element 6 |
| 11 | 0.7028 | 0.552508 | air |  |
| 12 | infinity | 0.1162 | 1.51633 / 64.1 | glass plate that carries the film |
| 13 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| magnification | magnification |  | -0.043478 |  | 0.0002 | printed | text (25), 1/23 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- All examples are calculated for the magnification 1/23, F/3.8 and a half field of 22 degrees (text
  (25)). The object distance is calculated from the magnification.
- The glass plate that carries the film (0.1162, index 1.51633) belongs to the calculation (text
  (25)). The text puts it behind lens IV without a distance. Here the film lies on its rear face.
  The place of a flat plate does not change the image. Its Abbe number is printed as "6.41", which
  is 64.1.
