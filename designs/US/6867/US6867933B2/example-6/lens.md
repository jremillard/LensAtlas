# Wide-angle lens for a digital camera that crops the picture, 4.72 mm, f/2.8, 110 degrees, example 6

- lens: US6867933B2/example-6
- source: US6867933B2
- example: Example 6, table 6 in text.md
- type: wide-angle camera lens
- elements: 7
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
and camera system incorporating it". It has 7 elements and 4 aspheric surfaces. The focal length is
4.72 mm at f/2.8, with a half field of 55 degrees.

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
| 1 | 14.185 | 1 | 1.81083 / 22.91 | element 1 |
| 2 | 6.801 | 0.5 | air |  |
| 3 | 3.166 | 2.442 | 1.85 / 40.04 | element 2, asphere |
| 4 | 1.782 | 0.431 | air | asphere |
| 5 | 31.3 | 1.236 | 1.68044 / 31.12 | element 3 |
| 6 | -3.947 | 0.533 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 4.602 | 1.869 | 1.7545 / 51.57 | element 4 |
| 9 | -3 | 1 | 1.7985 / 22.6 | element 5 |
| 10 | 16.816 | 0.069 | air |  |
| 11 | 3.391 | 1.72 | 1.493 / 58.34 | element 6, asphere |
| 12 | 44.496 | 0.8 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 | element 7 |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -8.29738E-03 | -1.36484E-03 | -2.28964E-04 | 2.7229E-05 |
| 4 | 0 | -4.04258E-02 | -2.11476E-02 | 9.57667E-03 | -2.17707E-03 |
| 11 | 0 | -1.8245E-02 | 4.28736E-03 | -7.39027E-04 | 6.11585E-05 |
| 12 | 0 | -7.19439E-02 | 1.55023E-02 | -1.80339E-03 | 1.21327E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.72 | mm | 0.0189 | printed | Example 6, table 6 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.03 | printed | Example 6, table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last plate is the cover glass of the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
