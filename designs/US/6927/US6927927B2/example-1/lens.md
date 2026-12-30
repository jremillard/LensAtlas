# Miniature camera lens, 2 elements, 2.119 mm, f/2.8

- lens: US6927927B2/example-1
- source: US6927927B2
- example: Example 1 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.119
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 2 elements
and 4 aspheric surfaces. The focal length is 2.119 mm at f/2.8.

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
| 2 | 14.004 | 0.934 | 1.53048 / 55.72 | element 1, asphere |
| 3 | -0.748 | 0.356 | air | asphere |
| 4 | -0.505 | 0.7 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -0.78 | 0.55 | air | asphere |
| 6 | infinity | 0.3 | 1.55671 / 58.56 |  |
| 7 | infinity | 0.7969123 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -6.0922E-01 | 4.2585E+00 | -2.708E+01 | 5.7074E+01 |
| 3 | 0 | 2.0595E-01 | 6.6693E-01 | -3.5879E+00 | 7.0076E+00 |
| 4 | -0.58339 | 6.9389E-01 | -7.3826E-01 | 4.9177E-01 | 4.065E+00 |
| 5 | -0.65527 | 1.8737E-01 | -1.3504E-01 | 1.0386E-01 | 4.7421E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.119 | mm | 0.00848 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.0051 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
