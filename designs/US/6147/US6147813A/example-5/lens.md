# Zoom lens, 3 elements, 28 to 52.64 mm, f/6.73 to 12.66

- lens: US6147813A/example-5
- source: US6147813A
- example: Example 5 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 52.64
- f_number: 6.73 to 12.66
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens". It has 3 elements and 2
aspheric surfaces. The focal length is 28 to 52.64 mm at f/6.73 to 12.66. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: not given. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d6 |
|---|---|---|---|---|
| 1 | 28 | 6.73 | 20.6029 | 5.756153 |
| 2 | 39.2 | 9.42 | 15.4922 | 17.4529 |
| 3 | 52.64 | 12.66 | 12.2319 | 31.4811 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50.2903 | 1.1 | 1.747898 / 36.5907 | element 1, asphere |
| 2 | 24.7752 | 2.13999 | air | asphere |
| 3 | 37.8499 | 3 | 1.488893 / 70.1878 | element 2 |
| 4 | -7.44993 | d4 | air |  |
| 5 | -13.8326 | 1 | 1.588121 / 62.0674 | element 3 |
| 6 | 495.329 | d6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.492914 | -9.67302E-04 | 2.08814E-05 | -9.42597E-07 | 3.63997E-08 |
| 2 | -14.1429 | -4.16743E-04 | 3.56787E-05 | -2.0533E-06 | 1.28731E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 39.2 | mm | 0.157 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 52.64 | mm | 0.211 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the middle focal length is printed as 34.19 and taken as 39.2, which follows
  from the printed space d4 exactly; it is 1.4 times the short one, like the other examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
