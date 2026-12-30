# Camera lens, 9 elements, 100 mm, f/1.4

- lens: US4025168A/example-3
- source: US4025168A
- example: Example 3 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle photographic lens".
It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/1.4, with a half
field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 6.6125 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 280.171 | 26.408 | 1.51874 / 64.5 | element 1 |
| 2 | 1566.384 | 0.408 | air |  |
| 3 | 146.351 | 9.184 | 1.56873 / 63.1 | element 2 |
| 4 | 61.974 | 30.776 | air |  |
| 5 | 210.804 | 7.388 | 1.54041 / 51 | element 3 |
| 6 | 72.03 | 34.245 | air |  |
| 7 | 209.388 | 57.102 | 1.80518 / 25.4 | element 4 |
| 8 | -538.87 | 13.225 | air |  |
| 9 | 2040.815 | 45.347 | 1.7859 / 44.1 | element 5 |
| 10 | -159.042 | 0.694 | air |  |
| 11 | -653.061 | 7.918 | 1.84666 / 23.9 | element 6 |
| 12 | 170.403 | 14.245 | air |  |
| 13 | -648.583 | 3.796 | 1.84666 / 23.9 | element 7 |
| 14 | 159.277 | 37.061 | 1.7725 / 49.7 | element 8 |
| 15 | -157.998 | 0.408 | air |  |
| 16 | 304.632 | 20.939 | 1.83481 / 42.8 | element 9 |
| 17 | -432.117 | 151.051 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 151.051 | mm | 0.3 | printed | Example 3 in text.md |
| f_a | focal length of groups 1 to 3 | surfaces 1 to 6 | -118.329 | mm | 0.3 | printed | Example 3 in text.md |
| f_b | focal length of groups 1 to 5 | surfaces 1 to 12 | -409.165 | mm | 0.8 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space after surface r6 is printed as 54.245. The printed sum of thicknesses (309.144) needs
  34.245, and with it all printed focal lengths and the image distance agree to five digits.
- Stop: the text says that the diaphragm is between the fourth and the fifth lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
