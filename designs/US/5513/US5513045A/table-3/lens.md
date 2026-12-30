# Very fast lens for television cameras, 8 elements, 6.2 mm, f/0.75

- lens: US5513045A/table-3
- source: US5513045A
- example: Table 3 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 0.75
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast aspherical lens system".
It has 8 elements and 2 aspheric surfaces. The focal length is 6.2 mm at f/0.75, with a half field
of 33.1 degrees.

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
- Half field: 33.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.594 | 2 | 1.804 / 46.6 | element 1 |
| 2 | 11.115 | 2.3 | air |  |
| 3 | 15.508 | 2 | 1.59015 / 61.4 | element 2 |
| 4 | 11.516 | 2.46 | air | asphere |
| 5 | 44.149 | 4.67 | 1.84666 / 23.8 | element 3 |
| 6 | -27.734 | 0.1 | air |  |
| 7 | 15.177 | 3.63 | 1.84666 / 23.8 | element 4 |
| 8 | 8.706 | 18.83 | air |  |
| 9 | -116.515 | 6.24 | 1.7725 / 49.6 | element 5 |
| 10 | -19.825 | 0.1 | air |  |
| 11 | 56.922 | 1.5 | 1.84666 / 23.9 | element 6 |
| 12 | 12.677 | 9.11 | 1.741 / 52.7 | element 7 |
| 13 | -65.032 | 0.1 | air |  |
| 14 | 13.69 | 5.37 | 1.6691 / 55.4 | element 8, asphere |
| 15 | 78.206 | 5.58 | air |  |
| 16 | infinity | 6 | 1.49782 / 66.8 | plate |
| 17 | infinity | 0.0003148573 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.1048E-04 | -5.9261E-07 | -6.2026E-10 | -6.073E-11 |
| 14 | 0 | -1.0222E-05 | 9.5822E-08 | -2.2265E-09 | 1.2981E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.0248 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the diaphragm in the long space between the front group (four lenses) and the rear
  group, surfaces 8 and 9, and does not print its distance.
- The radii of surfaces 6, 10 and 13 have lost their minus signs in the text. They have them here.
  Of all combinations of signs only this one gives the printed focal length and puts the image on
  surface 17, where the patent has it; the light on the axis is then sharp.
- The image lies on the back of the last block (surface 17), a window or filter in front of the
  picture tube or sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
