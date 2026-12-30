# Miniature camera lens, 3 elements, 3.469 mm, f/2.8

- lens: US6927927B2/example-19
- source: US6927927B2
- example: Example 19 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.469
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 3 elements
and 6 aspheric surfaces. The focal length is 3.469 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.173 | 1.103 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 2.584 | 0.602 | air | asphere |
| 3 | infinity | 0.328 | air | stop |
| 4 | 6.726 | 1.283 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -1.16 | 0.736 | air | asphere |
| 6 | -0.459 | 0.738 | 1.5834 / 30.23 | element 3, asphere |
| 7 | -0.68 | 0.3 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.48496 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.7958E-04 | 4.2137E-03 | -1.6799E-04 | -1.9193E-04 |
| 2 | 0 | 9.3253E-03 | 1.5533E-01 | -2.4491E-01 | 1.3194E-01 |
| 4 | 0 | -9.8391E-02 | 9.4609E-02 | -1.752E-01 | 1.2094E-01 |
| 5 | 0 | 4.4653E-02 | 5.5013E-02 | -1.2054E-01 | 1.1213E-01 |
| 6 | -0.86847 | 3.6562E-01 | 1.6321E-01 | -1.1039E-01 | 8.6597E-02 |
| 7 | -0.83718 | 1.5658E-01 | 6.6062E-02 | -2.8592E-02 | 7.5366E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.469 | mm | 0.0139 | printed | Example 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.0016 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
