# Wide-angle lens for a digital camera that crops the picture, 6.2 mm, f/2.8, 66 degrees, example 2

- lens: US6867933B2/example-2
- source: US6867933B2
- example: Example 2, table 2 in text.md
- type: wide-angle camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 2.8
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by Minolta Co., Ltd. from the patent "Image-taking apparatus, and camera
and camera system incorporating it". It has 6 elements and 6 aspheric surfaces. The focal length is
6.2 mm at f/2.8, with a half field of 33 degrees.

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
- Half field: 33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.319 | 2.014 | 1.493 / 58.34 | element 1, asphere |
| 2 | 1.923 | 0.641 | air | asphere |
| 3 | 1.642 | 1 | 1.493 / 58.34 | element 2, asphere |
| 4 | 9.08 | 0.518 | air | asphere |
| 5 | infinity | 0.469 | air | stop |
| 6 | 19.707 | 0.773 | 1.7985 / 22.6 | element 3 |
| 7 | 3.347 | 1.658 | 1.67249 / 50.95 | element 4 |
| 8 | -5.187 | 0.729 | air |  |
| 9 | -25.519 | 1.598 | 1.493 / 58.34 | element 5, asphere |
| 10 | 6.344 | 0.8 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.2 | element 6 |
| 12 | infinity | 0.502 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.07349E-02 | -3.11203E-03 | 6.45668E-04 | -2.93473E-05 |
| 2 | 0 | -9.04865E-02 | -1.99061E-02 | 1.1552E-02 | -2.00661E-03 |
| 3 | 0 | -4.30515E-03 | -6.46436E-03 | -4.08943E-03 | 3.01034E-03 |
| 4 | 0 | 8.02177E-02 | 2.1715E-02 | -2.39666E-02 | 2.0808E-02 |
| 9 | 0 | -5.16148E-03 | 6.29471E-03 | -1.31571E-03 | 1.44411E-04 |
| 10 | 0 | -5.82037E-02 | 9.88067E-03 | -1.14654E-03 | 9.81833E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.0248 | printed | Example 2, table 2 in text.md |
| bf | paraxial focus from the last surface |  | 0.502 | mm | 0.03 | printed | Example 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last plate is the cover glass of the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
