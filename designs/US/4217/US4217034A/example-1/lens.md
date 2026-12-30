# Camera lens, 8 elements, 100 mm, f/2.5

- lens: US4217034A/example-1
- source: US4217034A
- example: Example 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.5
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Retrofocus type wide angle
photographic lens". It has 8 elements with spherical surfaces only. The focal length is 100 mm at
f/2.5, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 5.935 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 276.34 | 13.26 | 1.51633 / 64.1 | element 1 |
| 2 | 1748.71 | 0.41 | air |  |
| 3 | 93.95 | 7.19 | 1.51112 / 60.5 | element 2 |
| 4 | 42.38 | 22.69 | air |  |
| 5 | 201.92 | 4.9 | 1.51454 / 54.7 | element 3 |
| 6 | 42 | 14.98 | air |  |
| 7 | 116.47 | 34.93 | 1.74077 / 27.8 | element 4 |
| 8 | -208.58 | 11.87 | air |  |
| 9 | -1869.36 | 16.04 | 1.58913 / 61.1 | element 5 |
| 10 | -66.96 | 0.57 | air |  |
| 11 | -118.34 | 10.88 | 1.80518 / 25.4 | element 6 |
| 12 | 139.95 | 9.64 | air |  |
| 13 | -360.8 | 14.03 | 1.51633 / 64.1 | element 7 |
| 14 | -66.6 | 0.41 | air |  |
| 15 | 402.67 | 13.08 | 1.51633 / 64.1 | element 8 |
| 16 | -157.14 | 156.241 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 156.241 | mm | 0.6 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space 34.93 is printed as d_8. It is d_7: the sum of all thicknesses is then 174.88 (174.87
  printed) and the focal length and the image distance follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
