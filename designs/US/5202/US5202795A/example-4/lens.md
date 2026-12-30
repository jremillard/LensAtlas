# Wide-field microscope eyepiece with a plastic asphere, 4 elements, 25 mm, f/12.5

- lens: US5202795A/example-4
- source: US5202795A
- example: Example 4
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: 12.5
- half_field_deg: 23.72
- wavelength_um: 0.5876
- reading: AI

## Description

A cheap wide-field eyepiece for microscopes and stereo microscopes, by Olympus. A molded plastic
lens with one aspheric surface flattens the picture; glass lenses in front and behind protect it
from scratches.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.72 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -75 | 6.83 | 1.773 / 49.6 | element 1 |
| 2 | -20.633 | 0.2 | air |  |
| 3 | 71.072 | 2.5 | 1.584 / 30.8 | element 2, plastic |
| 4 | 21.415 | 2.03 | air | asphere |
| 5 | 24.087 | 9.3 | 1.816 / 46.6 | element 3 |
| 6 | -25.038 | 2.65 | 1.847 / 23.8 | element 4 |
| 7 | 292.391 | 16.8579 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.2249 | 1.009E-05 | 1.795E-08 | 2.889E-11 | 6.709E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | data of example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the eye point (E.P.) is drawn but its distance is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
