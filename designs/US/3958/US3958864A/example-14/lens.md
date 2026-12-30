# Camera lens, 9 elements, 1 mm, f/2.1

- lens: US3958864A/example-14
- source: US3958864A
- example: Example 14 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.1
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2.1,
with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.035375 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.988 | 0.05362 | 1.623 | element 1 |
| 2 | 0.7849 | 0.30053 | air |  |
| 3 | -10.757 | 0.27752 | 1.7031 | element 2 |
| 4 | -3.0655 | 0.00262 | air |  |
| 5 | 0.9888 | 0.0568 | 1.7844 | element 3 |
| 6 | 0.584 | 0.26857 | air |  |
| 7 | 1.0145 | 0.49112 | 1.744 | element 4 |
| 8 | -1.6585 | 0.17648 | 1.6401 | element 5 |
| 9 | -1.1749 | 0.07075 | air |  |
| 10 | 1.544 | 0.0729 | 1.7013 | element 6 |
| 11 | 1.2392 | 0.11513 | air |  |
| 12 | -0.7751 | 0.04137 | 1.8466 | element 7 |
| 13 | 2.2732 | 0.06383 | air |  |
| 14 | -1.881 | 0.12565 | 1.729 | element 8 |
| 15 | -0.6893 | 0.00218 | air |  |
| 16 | 4.9915 | 0.15193 | 1.7347 | element 9 |
| 17 | -1.317666 | 1.2587 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 14 in text.md |
| bf | paraxial focus from the last surface |  | 1.2587 | mm | 0.006 | printed | Example 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness d7 (surface 14) is missing in the text. 0.12565 is calculated from the printed focal
  length; the image distance is then also the printed one.
- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
