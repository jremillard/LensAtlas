# Wide-field microscope eyepiece with a plastic asphere, 4 elements, 25 mm, f/12.5

- lens: US5202795A/example-1
- source: US5202795A
- example: Example 1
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
| 1 | -144.067 | 3 | 1.847 / 23.8 | element 1 |
| 2 | 31.071 | 8.7 | 1.697 / 48.5 | element 2 |
| 3 | -22.787 | 1.73 | air |  |
| 4 | 26.754 | 9.31 | 1.492 / 57.5 | element 3, plastic, asphere |
| 5 | -36.367 | 5.31 | air |  |
| 6 | -19.448 | 3.5 | 1.620 / 36.3 | element 4 |
| 7 | -54.844 | 10.63894 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.162 | 3.367E-06 | 1.277E-08 | 6.806E-11 | 1.69E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | data of example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the eye point (E.P.) is drawn but its distance is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
