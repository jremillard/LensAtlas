# Camera lens, 9 elements, 1 mm, f/2

- lens: US3982823A/table-1
- source: US3982823A
- example: Table 1 (Example 1) in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus wide-angle objective lens system
of large relative aperture". It has 9 elements with spherical surfaces only. The focal length is 1
mm at f/2, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0768 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.709 | 0.0707 | 1.64328 / 47.85 | element 1 |
| 2 | 0.88 | 0.2743 | air |  |
| 3 | 2.5246 | 0.1646 | 1.58913 / 61.11 | element 2 |
| 4 | -9.0518 | 0.0661 | air |  |
| 5 | 1.3704 | 0.0536 | 1.651 / 56.15 | element 3 |
| 6 | 0.4995 | 0.2571 | air |  |
| 7 | 1.1928 | 0.0821 | 1.7552 / 27.51 | element 4 |
| 8 | 3.4759 | 0.0357 | air |  |
| 9 | 3.6293 | 0.6179 | 1.6779 / 55.33 | element 5 |
| 10 | -0.8696 | 0.1536 | air |  |
| 11 | -0.885 | 0.0611 | 1.62004 / 36.25 | element 6 |
| 12 | 1.5573 | 0.1036 | air |  |
| 13 | -1.4292 | 0.0357 | 1.80518 / 25.43 | element 7 |
| 14 | 2.0409 | 0.1654 | 1.7725 / 49.57 | element 8 |
| 15 | -0.7961 | 0.0036 | air |  |
| 16 | 3.2359 | 0.1361 | 1.7725 / 49.57 | element 9 |
| 17 | -2.3112 | 1.3346 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 1 (Example 1) in text.md |
| bf | paraxial focus from the last surface |  | 1.3346 | mm | 0.006 | printed | Table 1 (Example 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies between components V and VI; its exact place in this space is not
  printed.
- Radius r16 is printed as -3.2359 in the description and as +3.2359 in the claim. With + the focal
  length and the back focus are the printed ones.
- The table was read by an AI from the text of the patent and traced before it was taken.
