# Camera lens, 9 elements, 36 mm, f/3.6

- lens: US6545824B2/example-3
- source: US6545824B2
- example: Example 3 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 3.6
- half_field_deg: 44.88
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Pentax Corporation from the patent "Wide-angle lens system". It has 9 elements and
2 aspheric surfaces. The focal length is 36 mm at f/3.6, with a half field of 44.88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.778 | 2.4 | 1.7725 / 49.6 | element 1 |
| 2 | 25.452 | 10.698 | air |  |
| 3 | 163.71 | 2.4 | 1.804 / 46.6 | element 2 |
| 4 | 26.571 | 0.2 | 1.53256 / 45.9 | element 3 |
| 5 | 22.112 | 12.719 | air | asphere |
| 6 | 66.269 | 7.388 | 1.80518 / 25.4 | element 4 |
| 7 | 199.085 | 4.362 | air |  |
| 8 | 47.927 | 15 | 1.51742 / 52.4 | element 5 |
| 9 | -54.997 | 8.627 | air |  |
| 10 | 38.717 | 7.201 | 1.48749 / 70.2 | element 6 |
| 11 | -34.813 | 1.501 | 1.801 / 35 | element 7 |
| 12 | -567.66 | 4.462 | air |  |
| 13 | infinity | 8.849 | air | stop |
| 14 | 69.873 | 1.5 | 1.80518 / 25.4 | element 8 |
| 15 | 33.942 | 1.231 | air |  |
| 16 | 115.692 | 4.462 | 1.58636 / 60.9 | element 9 |
| 17 | -47.652 | 58 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 8.51E-07 | -4.688E-09 | -3.171E-12 |
| 17 | 0 | 3.741E-06 | 4.418E-09 | 3.717E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 58 | mm | 0.216 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space after surface 7 is printed 4.632 for an object at infinity and taken
  as 4.362, two digits exchanged. With it the focal length is 36.00 and the image distance 58.00,
  both as printed (35.71 and 57.58 with the printed value), and the spaces before and behind the
  moving group add up to 12.989 at both settings.
- At the closest distance (magnification -0.1) the spaces after surfaces 7 and 9 are 6.788 and
  6.201.
- The table was read by an AI from the text of the patent and traced before it was taken.
