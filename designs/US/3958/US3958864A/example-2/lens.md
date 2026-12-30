# Camera lens, 8 elements, 1 mm, f/2.5

- lens: US3958864A/example-2
- source: US3958864A
- example: Example 2 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/2.5,
with a half field of 35.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0675 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8 | 0.06 | 1.623 | element 1 |
| 2 | 0.72 | 0.38 | air |  |
| 3 | infinity | 0.6 | 1.638 | element 2 |
| 4 | -1.8 | 0.01 | air |  |
| 5 | 1.25 | 0.1 | 1.744 | element 3 |
| 6 | 0.63 | 0.3 | air |  |
| 7 | 0.91 | 0.29 | 1.744 | element 4 |
| 8 | -0.91 | 0.35 | 1.638 | element 5 |
| 9 | -1.73 | 0.135 | air |  |
| 10 | -0.91 | 0.07 | 1.84 | element 6 |
| 11 | 1.45 | 0.06 | air |  |
| 12 | -3.35 | 0.165 | 1.71 | element 7 |
| 13 | -0.78 | 0.002 | air |  |
| 14 | infinity | 0.128 | 1.758 | element 8 |
| 15 | -1.40126 | 1.2614 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 1.2614 | mm | 0.006 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness d6 (surface 12) is missing in the description; claim 4 has 0.165. The space s56
  (surface 11) is printed as 0.050 in the description and 0.060 in the claim. With the two values of
  the claim the focal length is 1.00000 and the image distance 1.2614, both as printed.
- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
