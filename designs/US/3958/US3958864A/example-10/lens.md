# Camera lens, 10 elements, 1 mm, f/2.3

- lens: US3958864A/example-10
- source: US3958864A
- example: Example 10 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.3
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 10 elements with spherical surfaces only. The focal length is 1 mm at f/2.3,
with a half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.06275 behind surface 13, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8 | 0.06825 | 1.713 | element 1 |
| 2 | 1.47 | 0.052 | air |  |
| 3 | 1.8 | 0.0648 | 1.62 | element 2 |
| 4 | 0.8 | 0.402 | air |  |
| 5 | -2.7735 | 0.5646 | 1.639 | element 3 |
| 6 | -1.6863 | 0.0036 | air |  |
| 7 | 0.8416 | 0.06477 | 1.744 | element 4 |
| 8 | 0.6246 | 0.31046 | air |  |
| 9 | 0.9279 | 0.31654 | 1.744 | element 5 |
| 10 | -0.6246 | 0.112 | 1.67 | element 6 |
| 11 | 1.8 | 0.1095 | air |  |
| 12 | 3.1404 | 0.1855 | 1.702 | element 7 |
| 13 | -1.8 | 0.1255 | air |  |
| 14 | -0.8416 | 0.06488 | 1.848 | element 8 |
| 15 | 1.8 | 0.062 | air |  |
| 16 | -2.7735 | 0.1065 | 1.713 | element 9 |
| 17 | -0.8473 | 0.0266 | air |  |
| 18 | infinity | 0.16136 | 1.788 | element 10 |
| 19 | -1.16581 | 1.2591 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 10 in text.md |
| bf | paraxial focus from the last surface |  | 1.2591 | mm | 0.006 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius R4a' (surface 10) is missing in the text; the surface is cemented, so it is that of R4b.
- Radius R5 (surface 14) is printed as -0.416. Used: -0.8416, one digit lost; example 8, nearly the
  same lens, has -0.83832. Radius R7' (surface 19) is printed as plane. -1.16581 is calculated from
  the focal length, and example 8 has -1.163478. With both the image distance is the printed one,
  1.2591.
- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
