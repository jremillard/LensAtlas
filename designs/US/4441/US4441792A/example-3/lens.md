# Projection lens, 5 elements, 1 mm, f/5

- lens: US4441792A/example-3
- source: US4441792A
- example: Example 3 in text.md
- type: projection lens
- elements: 5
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
5 elements with spherical surfaces only. The focal length is 1 mm at f/5, with a half field of 12.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.1313 from surface 1.
- Stop: 0.0219 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3446 | 0.1461 | 1.72 / 50.2 | element 1 |
| 2 | 4.6621 | 0.1688 | air |  |
| 3 | -0.3246 | 0.0205 | 1.80518 / 25.4 | element 2 |
| 4 | 0.3854 | 0.0696 | air |  |
| 5 | 1.3077 | 0.2144 | 1.697 / 48.5 | element 3 |
| 6 | -0.3306 | 0.2108 | 1.72825 / 28.5 | element 4 |
| 7 | -0.5451 | 0.0697 | air |  |
| 8 | 0.9435 | 0.1443 | 1.7725 / 49.6 | element 5 |
| 9 | 28.7464 | 0.5037095 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints R7 = 0.5451 and N3 = 1.674. With R7 = -0.5451 and N3 = 1.697 (the
  glass of Abbe number 48.5 in the other examples) f = 1, f3/f = 0.4485 and the Petzval sum 0.09523
  of Table 1 all follow.
- The object distance is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
