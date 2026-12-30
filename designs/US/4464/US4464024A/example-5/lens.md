# Reproduction lens, 5 elements, 1 mm, f/3.8

- lens: US4464024A/example-5
- source: US4464024A
- example: Example 5, in text.md
- type: reproduction lens
- elements: 5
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

A reproduction lens by Canon Kabushiki Kaisha from the patent "Optical system for microfilm". It has 5
elements with spherical surfaces only. The focal length is 1 mm at f/3.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 23.9616 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.38437 | 0.083 | 1.72 / 43.7 | element 1 |
| 2 | -14.44521 | 0.0321 | air |  |
| 3 | -0.81511 | 0.0361 | 1.72825 / 28.5 | element 2 |
| 4 | 0.42484 | 0.0929 | air |  |
| 5 | -1.17706 | 0.1169 | 1.72 / 50.2 | element 3 |
| 6 | -0.44139 | 0.0053 | air |  |
| 7 | 0.80858 | 0.11 | 1.713 / 53.8 | element 4 |
| 8 | 16.42664 | 0.1347 | air |  |
| 9 | -2.17774 | 0.0493 | 1.57501 / 41.5 | element 5 |
| 10 | 1.10575 | 0.530902 | air |  |
| 11 | infinity | 0.1162 | 1.51633 / 64.1 | glass plate that carries the film |
| 12 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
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
