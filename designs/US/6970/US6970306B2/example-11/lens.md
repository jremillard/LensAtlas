# Phone camera lens of three aspheric lenses with the stop in front, 3.28 mm, f/3, example 11

- lens: US6970306B2/example-11
- source: US6970306B2
- example: Example 11 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.28
- f_number: 3
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Seiko Epson Corporation from the patent "Imaging lens". It has 4 elements and
6 aspheric surfaces. The focal length is 3.28 mm at f/3, with a half field of 32.5 degrees.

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
| 1 | infinity | 0.299 | air | stop |
| 2 | 1.91 | 1.403 | 1.494 / 57.4 | element 1, asphere |
| 3 | -1.439 | 0.235 | air | asphere |
| 4 | -0.561 | 0.7 | 1.659 / 39.7 | element 2, asphere |
| 5 | -1.524 | 0.1 | air | asphere |
| 6 | 1.149 | 1.029 | 1.494 / 57.4 | element 3, asphere |
| 7 | 2.347 | 0.619 | air | asphere |
| 8 | infinity | 0.55 | 1.5168 / 64.2 | element 4 |
| 9 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 2.112 | -4.9972E-02 | -2.1125E-02 | -2.1498E-02 | -1.0551E-02 |
| 3 | -0.261 | -3.2111E-02 | -9.9061E-02 | 7.7325E-02 | 2.6413E-02 |
| 4 | -2.24 | -2.9392E-01 | 3.1603E-01 | -1.3578E-01 | 5.004E-02 |
| 5 | -0.855 | 2.6745E-02 | 6.7556E-02 | -1.2164E-02 | 0 |
| 6 | -4.637 | 2.1345E-03 | -3.859E-03 | 3.1099E-04 | 0 |
| 7 | -5.563 | -3.4191E-03 | -2.81E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.28 | mm | 0.0131 | printed | Example 11 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.1 | printed | Example 11 in text.md |
| f1 | focal length of lens 1 | surfaces 2 and 3 alone | 1.93 | mm | 0.02 | printed | table 7 in text.md |
| f2 | focal length of lens 2 | surfaces 4 and 5 alone | -1.89 | mm | 0.02 | printed | table 7 in text.md |
| f3 | focal length of lens 3 | surfaces 6 and 7 alone | 3.55 | mm | 0.0355 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The flat plate in front of the sensor is given as "glass" without numbers; 1.5168 / 64.2 (BK7) is
  used here.
- The paraxial image lies 0.486 mm behind the plate, the printed distance 0.5 mm is that of the
  sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
