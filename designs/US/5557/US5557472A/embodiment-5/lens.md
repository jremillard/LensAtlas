# Camera lens, 8 elements, 12.3 mm, f/0.82

- lens: US5557472A/embodiment-5
- source: US5557472A
- example: Table 5, Fifth Embodiment in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.3
- f_number: 0.82
- half_field_deg: 18.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast aspherical lens system".
It has 8 elements and 1 aspheric surface. The focal length is 12.3 mm at f/0.82, with a half field
of 18.7 degrees.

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
- Half field: 18.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.706 | 3.76 | 1.847 / 23.9 | element 1 |
| 2 | 80.543 | 0.1 | air |  |
| 3 | 35.124 | 2.25 | 1.4875 / 67.9 | element 2 |
| 4 | 7.7 | 3.23 | air |  |
| 5 | -52.624 | 3.34 | 1.847 / 42.3 | element 3 |
| 6 | -16.644 | 1.26 | air |  |
| 7 | -10.517 | 1.5 | 1.83337 / 24.3 | element 4 |
| 8 | -46.334 | 4.34 | air |  |
| 9 | -24.549 | 1.5 | 1.847 / 23.9 | element 5 |
| 10 | 20.449 | 8.72 | 1.804 / 46.6 | element 6 |
| 11 | -17.571 | 0.1 | air |  |
| 12 | 24.372 | 7.49 | 1.63569 / 59.1 | element 7 |
| 13 | -38.638 | 0.11 | air |  |
| 14 | 18.969 | 6.49 | 1.6691 / 55.4 | element 8, asphere |
| 15 | 39.925 | 5.73 | air |  |
| 16 | infinity | 6 | 1.49782 / 66.8 | plane plate |
| 17 | infinity | -0.009616768 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -8.5653E-06 | -1.7691E-07 | 1.769E-09 | -1.7354E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.3 | mm | 0.0492 | printed | Table 5, Fifth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: the minus signs of radii 5, 6, 7, 8, 9, 11 and 13 are lost in the text and
  were put back. Only so are the focal length 12.30 and the image distance as printed.
- The image lies near the last plane surface.
- Stop: the text says that it is between the front and the rear lens group, in the space after
  surface 8. It does not print its place.
- The table was read by an AI from the text of the patent and traced before it was taken.
