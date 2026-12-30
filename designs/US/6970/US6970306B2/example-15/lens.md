# Phone camera lens of three aspheric lenses with the stop in front, 3.89 mm, f/2.77, example 15

- lens: US6970306B2/example-15
- source: US6970306B2
- example: Example 15 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 2.77
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Seiko Epson Corporation from the patent "Imaging lens". It has 4 elements and
6 aspheric surfaces. The focal length is 3.89 mm at f/2.77, with a half field of 32.5 degrees.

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
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.712 | air | stop |
| 2 | 2.561 | 1.591 | 1.499 / 81.6 | element 1, asphere |
| 3 | 127.84 | 0.664 | air | asphere |
| 4 | -3.026 | 0.724 | 1.747 / 49.3 | element 2, asphere |
| 5 | -1.307 | 0.1 | air | asphere |
| 6 | 12.888 | 0.99 | 1.935 / 20.9 | element 3, asphere |
| 7 | 1.911 | 0.668 | air | asphere |
| 8 | infinity | 0.55 | 1.5168 / 64.2 | element 4 |
| 9 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.899 | -8.3599E-03 | 1.2552E-03 | -4.8662E-04 | -3.95E-04 |
| 3 | 0 | -1.3908E-02 | -2.9647E-03 | -9.7822E-04 | 0 |
| 4 | -2.579 | -3.999E-02 | 4.5608E-02 | -9.1653E-03 | 5.5428E-04 |
| 5 | -2.572 | -8.658E-03 | 1.0179E-02 | 3.6826E-03 | 0 |
| 6 | 4.32 | 5.5607E-03 | -1.0275E-02 | 8.3805E-04 | 0 |
| 7 | -8.046 | -1.4456E-02 | -2.7133E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | Example 15 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.1 | printed | Example 15 in text.md |
| f1 | focal length of lens 1 | surfaces 2 and 3 alone | 5.22 | mm | 0.0522 | printed | table 7 in text.md |
| f2 | focal length of lens 2 | surfaces 4 and 5 alone | 2.61 | mm | 0.0261 | printed | table 7 in text.md |
| f3 | focal length of lens 3 | surfaces 6 and 7 alone | -2.51 | mm | 0.0251 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The flat plate in front of the sensor is given as "glass" without numbers; 1.5168 / 64.2 (BK7) is
  used here.
- The paraxial image lies 0.472 mm behind the plate, the printed distance 0.5 mm is that of the
  sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
