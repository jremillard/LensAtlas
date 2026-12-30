# Projection lens, 6 elements, 1 mm, f/5

- lens: US4441792A/example-20
- source: US4441792A
- example: Example 20 in text.md
- type: projection lens
- elements: 6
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
6 elements with spherical surfaces only. The focal length is 1 mm at f/5, with a half field of 12.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.1122 from surface 1.
- Stop: 0.0099 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.298 | 0.188 | 1.72 / 50.2 | element 1 |
| 2 | -1.3058 | 0.0778 | air |  |
| 3 | -0.2875 | 0.0574 | 1.80518 / 25.4 | element 2 |
| 4 | 0.3573 | 0.1482 | air |  |
| 5 | -0.5748 | 0.0653 | 1.60311 / 60.7 | element 3 |
| 6 | -0.4784 | 0.1083 | air |  |
| 7 | 1.1557 | 0.1496 | 1.697 / 48.5 | element 4 |
| 8 | -1.383 | 0.1051 | 1.72825 / 28.5 | element 5 |
| 9 | -1.6648 | 0.0258 | air |  |
| 10 | 0.7112 | 0.1017 | 1.7725 / 49.6 | element 6 |
| 11 | 2.7318 | 0.3361125 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints D9 = 0.0158. With 0.0258 f3/f = 0.5096 follows and f = 1.0009; the
  Petzval sum 0.11143 of Table 2 shows that the radii and glasses are as printed.
- The object distance is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
