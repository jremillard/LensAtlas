# Wide-angle lens for a digital camera that crops the picture, 6.2 mm, f/2, 84 degrees, example 3

- lens: US6867933B2/example-3
- source: US6867933B2
- example: Example 3, table 3 in text.md
- type: wide-angle camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by Minolta Co., Ltd. from the patent "Image-taking apparatus, and camera
and camera system incorporating it". It has 6 elements and 6 aspheric surfaces. The focal length is
6.2 mm at f/2, with a half field of 42 degrees.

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
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.489 | 5 | 1.493 / 58.34 | element 1, asphere |
| 2 | 3.369 | 2.09 | air | asphere |
| 3 | 6.139 | 1.259 | 1.53048 / 55.72 | element 2, asphere |
| 4 | -9.886 | 2.121 | air | asphere |
| 5 | infinity | 1.533 | air | stop |
| 6 | 5.529 | 1.398 | 1.7545 / 51.57 | element 3 |
| 7 | -8.944 | 1 | 1.7985 / 22.6 | element 4 |
| 8 | 12.53 | 2.032 | air |  |
| 9 | 4.794 | 1.966 | 1.493 / 58.34 | element 5, asphere |
| 10 | 5.264 | 0.8 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.2 | element 6 |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.55841E-03 | -8.15535E-05 | 9.58815E-06 | -1.80551E-07 |
| 2 | 0 | -1.57568E-02 | 2.38799E-04 | 2.99959E-05 | -3.11617E-06 |
| 3 | 0 | -4.09647E-03 | -5.69021E-04 | 3.14238E-05 | 1.53696E-07 |
| 4 | 0 | -5.90371E-04 | -5.13317E-04 | 3.31641E-05 | -1.11499E-06 |
| 9 | 0 | -3.56593E-03 | 4.22577E-04 | -6.52306E-05 | -1.20078E-06 |
| 10 | 0 | -2.48066E-02 | 2.54331E-03 | -2.45458E-04 | 9.3949E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.0248 | printed | Example 3, table 3 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.03 | printed | Example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last plate is the cover glass of the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
