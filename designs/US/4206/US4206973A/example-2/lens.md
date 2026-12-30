# Wide-angle lens, 9 elements, 100 mm, f/2.8

- lens: US4206973A/example-2
- source: US4206973A
- example: Example 2 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Retrofocus type wide-angle objective".
It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half
field of 41.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 4.08 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 233.696 | 13.45 | 1.65844 / 50.9 | element 1 |
| 2 | 962.989 | 0.61 | air |  |
| 3 | 164.218 | 5.31 | 1.68893 / 31.1 | element 2 |
| 4 | 50.067 | 15.95 | air |  |
| 5 | 140.4 | 10.61 | 1.68893 / 31.1 | element 3 |
| 6 | -897.416 | 4.49 | air |  |
| 7 | -452.406 | 3.27 | 1.65844 / 50.9 | element 4 |
| 8 | 48.627 | 9.87 | air |  |
| 9 | 83.678 | 53.37 | 1.69895 / 30.1 | element 5 |
| 10 | -313.835 | 8.16 | air |  |
| 11 | 417.888 | 18.85 | 1.7725 / 49.6 | element 6 |
| 12 | -84.507 | 7.73 | air |  |
| 13 | -80.807 | 3.67 | 1.80518 / 25.4 | element 7 |
| 14 | 175.545 | 3.67 | air |  |
| 15 | -250.479 | 9.7 | 1.6935 / 53.2 | element 8 |
| 16 | -67.241 | 0.61 | air |  |
| 17 | -480.878 | 8.27 | 1.6935 / 53.2 | element 9 |
| 18 | -128.052 | 147.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 147.6 | mm | 0.15 | printed | Example 2 in text.md |
| f_b | focal length of the group of lenses 1 to 4 | surfaces 1 to 8 | -58.4 | mm | 0.1 | printed | F_I in text.md |
| f_a | focal length of the group of lenses 1 to 3 | surfaces 1 to 6 | -1170.2 | mm | 0.6 | printed | F_III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies between the fifth and the sixth lens; its exact place in this space is
  not printed.
- Space 6 closes to 2.2 for a near object at 1/10 of its size.
- The patent does not say where the diaphragm is.
- The table was read by an AI from the text of the patent and traced before it was taken.
