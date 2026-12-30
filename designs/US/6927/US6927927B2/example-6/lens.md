# Miniature camera lens, 2 elements, 2.804 mm, f/2.4

- lens: US6927927B2/example-6
- source: US6927927B2
- example: Example 6 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.804
- f_number: 2.4
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 2 elements
and 4 aspheric surfaces. The focal length is 2.804 mm at f/2.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 10.855 | 1.481 | 1.53048 / 55.72 | element 1, asphere |
| 3 | -1.144 | 1.053 | air | asphere |
| 4 | -0.581 | 0.829 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -0.775 | 0.3 | air | asphere |
| 6 | infinity | 0.5 | 1.55671 / 58.56 |  |
| 7 | infinity | 0.4608593 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.5651E-01 | 1.1167E-01 | -3.2391E-01 | 3.4248E-02 |
| 3 | 0 | 4.1892E-02 | 7.6547E-02 | -1.4162E-01 | 1.0402E-01 |
| 4 | -0.80042 | 2.8237E-01 | 1.7718E-01 | -1.6551E-01 | 8.915E-02 |
| 5 | -0.75537 | 1.8871E-01 | 6.7706E-02 | -4.2828E-02 | 1.4796E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.804 | mm | 0.0112 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.0045 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
