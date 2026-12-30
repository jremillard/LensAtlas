# Camera lens, 13 elements, 100 mm, f/2.8

- lens: US3976367A/example-2
- source: US3976367A
- example: Table II in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Retrofocus type wide angle
lens of low F-number". It has 13 elements with spherical surfaces only. The focal length is 100 mm
at f/2.8, with a half field of 47.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.2 | 5.84 | 1.6968 / 55.7 | element 1 |
| 2 | 110.9 | 78.58 | air |  |
| 3 | 2434.5 | 39 | 1.5955 / 39.2 | element 2 |
| 4 | -369.4 | 0.53 | air |  |
| 5 | 132.9 | 8.91 | 1.6237 / 46.9 | element 3 |
| 6 | 59.3 | 37.58 | air |  |
| 7 | 185.1 | 14.6 | 1.8061 / 40.8 | element 4 |
| 8 | 85.4 | 12.17 | air |  |
| 9 | infinity | 3.89 | 1.5168 / 64.2 | filter, element 5 |
| 10 | infinity | 4.86 | air |  |
| 11 | 420.8 | 11.44 | 1.834 / 37.2 | element 6 |
| 12 | 92.6 | 20.88 | 1.7552 / 27.5 | element 7 |
| 13 | -165.7 | 7.3 | air |  |
| 14 | 134.7 | 24.34 | 1.5892 / 41.1 | element 8 |
| 15 | -211.6 | 1.85 | air |  |
| 16 | 35056.8 | 8.42 | 1.8051 / 25.4 | element 9 |
| 17 | 77.4 | 13.13 | 1.67 / 47.3 | element 10 |
| 18 | 169.7 | 9.73 | air |  |
| 19 | -3408.3 | 17.72 | 1.6134 / 57.4 | element 11 |
| 20 | -105.6 | 0.43 | air |  |
| 21 | 299 | 5.89 | 1.8466 / 23.9 | element 12 |
| 22 | 106.5 | 14.6 | air |  |
| 23 | 841.8 | 18.45 | 1.5891 / 61.1 | element 13 |
| 24 | -147.5 | 183.95 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table II in text.md |
| bf | paraxial focus from the last surface |  | 183.95 | mm | 0.6 | printed | Table II in text.md |
| f_a | focal length of lenses 1 to 4 | surfaces 1 to 8 | -62.89 | mm | 0.3 | printed | text.md, Table II |
| f_b | focal length of lenses 1 to 6, with the filter | surfaces 1 to 13 | -239.8 | mm | 1.2 | printed | text.md, Table II |
| f_c | focal length of lenses 1 to 7, with the filter | surfaces 1 to 15 | 90.74 | mm | 0.4 | printed | text.md, Table II |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number and field: the text says about 2.8 and about 95 degrees for the lens of the invention.
- The patent gives the thickness of the filter, but not its index. Used: 1.5168 (plain crown glass).
- In the text the glasses of the lenses L11 and L12 stand one line off (1.8466 behind surface r18,
  1.5891 behind r20). They belong to surfaces r19 and r21. With them the focal length, the back
  focus and the three printed focal lengths of the front groups agree.
- The table was read by an AI from the text of the patent and traced before it was taken.
