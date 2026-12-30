# Projection lens, 7 elements, 1 mm, f/5

- lens: US4441792A/example-18
- source: US4441792A
- example: Example 18 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5
- half_field_deg: 12.6
- magnification: -0.12343
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Telecentric projection lenses". It has
7 elements with spherical surfaces only. The focal length is 1 mm at f/5, with a half field of 12.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.1231 from surface 1.
- Stop: 0.0156 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4616 | 0.1423 | 1.72 / 50.2 | element 1 |
| 2 | -2.5065 | 0.1625 | air |  |
| 3 | -0.4707 | 0.0522 | 1.80518 / 25.4 | element 2 |
| 4 | 0.6353 | 0.1537 | air |  |
| 5 | -0.5035 | 0.1863 | 1.60311 / 60.7 | element 3 |
| 6 | -0.5187 | 0.0037 | air |  |
| 7 | 3.1351 | 0.1227 | 1.757 / 47.9 | element 4 |
| 8 | -1.4508 | 0.0037 | air |  |
| 9 | 2.1422 | 0.1286 | 1.697 / 48.5 | element 5 |
| 10 | -1.3417 | 0.1032 | 1.72825 / 28.5 | element 6 |
| 11 | 27.4187 | 0.0895 | air |  |
| 12 | 0.7259 | 0.1182 | 1.7725 / 49.6 | element 7 |
| 13 | 1.2478 | 0.4359178 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints D7 = 1.1227. With 0.1227 f = 1, f3/f = 0.5736 follow.
- The object distance is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
