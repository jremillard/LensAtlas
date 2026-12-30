# Camera lens, 9 elements, 1 mm, f/2.8

- lens: US3958864A/example-23
- source: US3958864A
- example: Example 23 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2.8,
with a half field of 36.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.046501 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.91258 | 0.061001 | 1.66787 | element 1 |
| 2 | 0.67632 | 0.325923 | air |  |
| 3 | -1.72515 | 0.354358 | 1.5781 | element 2 |
| 4 | -1.35142 | 0.176911 | air |  |
| 5 | 0.96714 | 0.088581 | 1.744 | element 3 |
| 6 | 0.59037 | 0.237079 | air |  |
| 7 | 0.878 | 0.109338 | 1.74367 | element 4 |
| 8 | 3.11418 | 0.131277 | air |  |
| 9 | 1.09391 | 0.126153 | 1.68135 | element 5 |
| 10 | -1.36081 | 0.093002 | air |  |
| 11 | -0.93251 | 0.157181 | 1.48842 | element 6 |
| 12 | 0.86196 | 0.055386 | air |  |
| 13 | -5.5414 | 0.036662 | 1.80031 | element 7 |
| 14 | 0.6614 | 0.133165 | 1.51009 | element 8 |
| 15 | -0.73466 | 0.002002 | air |  |
| 16 | -11.12371 | 0.066729 | 1.7147 | element 9 |
| 17 | -1.5751 | 1.3547 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 23 in text.md |
| bf | paraxial focus from the last surface |  | 1.3547 | mm | 0.006 | printed | Example 23 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
