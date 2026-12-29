# Zoom lens, 15 elements, 10 to 12.82 mm, f/2.05 to 2.63

- lens: US9250427B2/example-5
- source: US9250427B2
- example: Example 5, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 10 to 12.82
- f_number: 2.05 to 2.63
- half_field_deg: 38.9 to 31.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection lens and projection display
apparatus". It has 15 elements with spherical surfaces only. The focal length is 10 to 12.82 mm at
f/2.05 to 2.63, with a half field of 38.9 to 31.9 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d8 | d10 | d12 | d16 | d18 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.05 | 38.9 | infinity | 6.8776 | 2.091 | 8.1448 | 29.2449 | 5.7333 | 1.0563 | 0.00079 |
| 2 | 12.9 | 2.63 | 31.8 | infinity | 6.8776 | 2.091 | 2.3165 | 19.5347 | 17.2528 | 5.0754 | 0.001 |
| 3 | 9.97 | 2.05 | 39 | 1300 | 7.8916 | 1.8882 | 7.4429 | 29.2449 | 5.7333 | 1.0563 | 0.000778 |
| 4 | 12.87 | 2.63 | 31.9 | 1300 | 7.8916 | 1.8882 | 1.6145 | 19.5347 | 17.2528 | 5.0754 | 0.001078 |
| 5 | 9.92 | 2.05 | 39 | 480 | 9.3757 | 1.6176 | 6.4067 | 29.2449 | 5.7333 | 1.0563 | 0.000729 |
| 6 | 12.82 | 2.63 | 31.9 | 480 | 9.3757 | 1.6176 | 0.5784 | 19.5347 | 17.2528 | 5.0754 | 0.000898 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.3539 | 4.9936 | 1.7725 / 49.6 | element 1 |
| 2 | 134.3574 | 0.1036 | air |  |
| 3 | 28.4845 | 1.2948 | 1.7725 / 49.6 | element 2 |
| 4 | 15.4803 | 5.1328 | air |  |
| 5 | 46.4711 | 1.0876 | 1.7725 / 49.6 | element 3 |
| 6 | 18.4127 | 5.3798 | air |  |
| 7 | -39.2386 | 0.8801 | 1.84666 / 23.78 | element 4 |
| 8 | 41.532 | d8 | air |  |
| 9 | -27.1317 | 1.0514 | 1.62041 / 60.29 | element 5 |
| 10 | -48.9235 | d10 | air |  |
| 11 | -29.4896 | 2.742 | 1.59551 / 39.24 | element 6 |
| 12 | -21.3001 | d12 | air |  |
| 13 | infinity | 2.619 | 1.834 / 37.16 | element 7 |
| 14 | -53.2809 | 0.1037 | air |  |
| 15 | 40.4993 | 2.6337 | 1.7725 / 49.6 | element 8 |
| 16 | 166.4782 | d16 | air |  |
| 17 | 58.0447 | 1.4926 | 1.48749 / 70.23 | element 9 |
| 18 | -68.2003 | d18 | air |  |
| 19 | 22.6358 | 1.1414 | 1.53172 / 48.84 | element 10 |
| 20 | 14.676 | 1.4685 | air |  |
| 21 | 171.3657 | 1.8837 | 1.48749 / 70.23 | element 11 |
| 22 | -27.192 | 0.9804 | air |  |
| 23 | -13.4521 | 0.6782 | 1.8061 / 33.27 | element 12 |
| 24 | 26.6124 | 3.8319 | 1.497 / 81.54 | element 13 |
| 25 | -20.4337 | 1.9283 | air |  |
| 26 | 76.1922 | 5.6175 | 1.48749 / 70.23 | element 14 |
| 27 | -17.9649 | d27 | air |  |
| 28 | 44.272 | 3.3653 | 1.5168 / 64.2 | element 15 |
| 29 | -60.0206 | 9.8498 | air |  |
| 30 | infinity | 15.5519 | 1.5168 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 12.9 | mm | 0.0516 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 9.97 | mm | 0.0399 | printed | TABLE-US-00014 or the text next to it |
| f_4 | focal length | position 4 | 12.87 | mm | 0.0515 | printed | TABLE-US-00014 or the text next to it |
| f_5 | focal length | position 5 | 9.92 | mm | 0.0397 | printed | TABLE-US-00014 or the text next to it |
| f_6 | focal length | position 6 | 12.82 | mm | 0.0513 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, distance
  to the image, object distance.
- Positions 1-2 are for projection distance infinity, 3-4 for 1300 and 5-6 for 480 (projection
  distance taken from surface 1, in the units normalized to f = 10).
