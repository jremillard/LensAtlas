# Reproduction lens, 5 elements, 1 mm, f/3.8

- lens: US4464024A/example-7
- source: US4464024A
- example: Example 7, in text.md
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
- reading: AI

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Optical system for microfilm". It has 5
elements with spherical surfaces only. The focal length is 1 mm at f/3.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 23.8895 from surface 1.
- Stop: 0.0036 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.39115 | 0.082 | 1.60342 / 38 | element 1 |
| 2 | 77.76424 | 0.0287 | air |  |
| 3 | -0.76933 | 0.0361 | 1.72825 / 28.5 | element 2 |
| 4 | 0.48654 | 0.0584 | air |  |
| 5 | -1.39261 | 0.1897 | 1.713 / 53.8 | element 3 |
| 6 | -0.45525 | 0.0053 | air |  |
| 7 | 0.67584 | 0.1444 | 1.713 / 53.8 | element 4 |
| 8 | 5.72687 | 0.1394 | air |  |
| 9 | 2.46149 | 0.0495 | 1.64769 / 33.8 | element 5 |
| 10 | 0.59315 | 0.58173 | air |  |
| 11 | infinity | 0.1162 | 1.51633 / 64.1 | glass plate that carries the film |
| 12 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | lens table of Example 7 in text.md |
| magnification | magnification |  | -0.043478 |  | 0.0002 | printed | text (25), 1/23 |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- All examples are calculated for the magnification 1/23, F/3.8 and a half field of 22 degrees (text
  (25)). The object distance is calculated from the magnification.
- The glass plate that carries the film (0.1162, index 1.51633) belongs to the calculation (text
  (25)). The text puts it behind lens IV without a distance. Here the film lies on its rear face.
  The place of a flat plate does not change the image. Its Abbe number is printed as "6.41", which
  is 64.1.
