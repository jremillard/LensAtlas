# Very fast lens for television cameras, 8 elements, 6.2 mm, f/0.75

- lens: US5513045A/table-4
- source: US5513045A
- example: Table 4 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 0.75
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast aspherical lens system".
It has 8 elements and 2 aspheric surfaces. The focal length is 6.2 mm at f/0.75, with a half field
of 34.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 1.61 | 1.59 / 61.1 | element 1 |
| 2 | 9.691 | 3.01 | air | asphere |
| 3 | 35.14 | 4.07 | 1.84666 / 23.8 | element 2 |
| 4 | -39.336 | 0.35 | air |  |
| 5 | 20.213 | 1.53 | 1.8 | element 3 |
| 6 | 8.467 | 2.19 | air |  |
| 7 | 35.919 | 4.59 | 1.84 | element 4 |
| 8 | 115.979 | 11.25 | air |  |
| 9 | -76.231 | 6.23 | 1.804 / 46.6 | element 5 |
| 10 | -17.675 | 0.1 | air |  |
| 11 | 86.435 | 1.5 | 1.84666 / 23.9 | element 6 |
| 12 | 12.255 | 8.93 | 1.7725 / 49.6 | element 7 |
| 13 | -60.601 | 0.1 | air |  |
| 14 | 14.034 | 5.53 | 1.6691 / 55.4 | element 8, asphere |
| 15 | 3881.363 | 5.01 | air |  |
| 16 | infinity | 6 | 1.49782 / 66.8 | plate |
| 17 | infinity | 0.001047008 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.0916E-04 | 5.5423E-08 | -2.091E-08 | 4.3745E-11 |
| 14 | 0 | -1.8124E-05 | -2.6403E-07 | 4.4781E-09 | -3.1702E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.0248 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the diaphragm in the long space between the front group (four lenses) and the rear
  group, surfaces 8 and 9, and does not print its distance.
- The patent prints 1.80000 and 1.84000 with an Abbe number of 0 for surfaces 5 and 7. These are not
  real glasses; the lens is not corrected for color there.
- The radii of surfaces 4, 9, 10 and 13 have lost their minus signs in the text. They have them
  here. Of all combinations of signs only this one gives the printed focal length and puts the image
  on surface 17, where the patent has it; the light on the axis is then sharp.
- The image lies on the back of the last block (surface 17), a window or filter in front of the
  picture tube or sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
