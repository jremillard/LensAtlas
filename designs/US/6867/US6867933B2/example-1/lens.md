# Wide-angle lens for a digital camera that crops the picture, 4.72 mm, f/2.8, 110 degrees, example 1

- lens: US6867933B2/example-1
- source: US6867933B2
- example: Example 1, table 1 in text.md
- type: wide-angle camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.72
- f_number: 2.8
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by Minolta Co., Ltd. from the patent "Image-taking apparatus, and camera
and camera system incorporating it". It has 6 elements and 4 aspheric surfaces. The focal length is
4.72 mm at f/2.8, with a half field of 55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.79 | 2.011 | 1.493 / 58.34 | element 1, asphere |
| 2 | 1.968 | 0.729 | air | asphere |
| 3 | -56.369 | 1.226 | 1.62406 / 41.78 | element 2 |
| 4 | -4.224 | 0.701 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 4.523 | 1.885 | 1.69829 / 53.68 | element 3 |
| 7 | -3 | 1 | 1.7985 / 22.6 | element 4 |
| 8 | 92.203 | 0.229 | air |  |
| 9 | 4.149 | 1.519 | 1.493 / 58.34 | element 5, asphere |
| 10 | 8.413 | 0.8 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.2 | element 6 |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.27873E-02 | -3.84221E-03 | 6.0876E-04 | -2.84514E-05 |
| 2 | 0 | -4.30295E-02 | -1.15384E-02 | 6.59233E-03 | -1.27669E-03 |
| 9 | 0 | -2.70423E-02 | 7.87697E-03 | -1.65341E-03 | 1.37393E-04 |
| 10 | 0 | -9.26774E-02 | 1.96628E-02 | -2.47074E-03 | 1.45771E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.72 | mm | 0.0189 | printed | Example 1, table 1 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.03 | printed | Example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last plate is the cover glass of the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
