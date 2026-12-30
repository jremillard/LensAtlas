# Wide-angle lens for a digital camera that crops the picture, 4.62 mm, f/2, 110 degrees, example 7

- lens: US6867933B2/example-7
- source: US6867933B2
- example: Example 7, table 7 in text.md
- type: wide-angle camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.62
- f_number: 2
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by Minolta Co., Ltd. from the patent "Image-taking apparatus, and camera
and camera system incorporating it". It has 7 elements and 4 aspheric surfaces. The focal length is
4.62 mm at f/2, with a half field of 55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.392 | 1.836 | 1.493 / 58.34 | element 1, asphere |
| 2 | 3.994 | 1.805 | air | asphere |
| 3 | -12.901 | 2.412 | 1.74102 / 39.89 | element 2 |
| 4 | 4.563 | 1.126 | air |  |
| 5 | 6.512 | 3 | 1.84966 / 37.47 | element 3 |
| 6 | -10.038 | 1.58 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 5.32 | 1.715 | 1.71126 / 53.15 | element 4 |
| 9 | -3.606 | 1 | 1.84671 / 23.96 | element 5 |
| 10 | 157.235 | 2.145 | air |  |
| 11 | 4.262 | 1.682 | 1.493 / 58.34 | element 6, asphere |
| 12 | 4.913 | 0.8 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 | element 7 |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.26213E-03 | -2.00416E-04 | 1.22278E-05 | -2.41038E-07 |
| 2 | 0 | -6.34284E-03 | -3.23844E-04 | 4.44018E-05 | -2.067E-06 |
| 11 | 0 | -6.99119E-03 | 7.32953E-04 | -1.4984E-04 | 1.28862E-06 |
| 12 | 0 | -2.11291E-02 | 2.98869E-03 | -4.77587E-04 | 2.47983E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.62 | mm | 0.0185 | printed | Example 7, table 7 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.03 | printed | Example 7, table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last plate is the cover glass of the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
