# Phone camera lens of three aspheric lenses with the stop in front, 3.28 mm, f/3.02, example 12

- lens: US6970306B2/example-12
- source: US6970306B2
- example: Example 12 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.28
- f_number: 3.02
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Seiko Epson Corporation from the patent "Imaging lens". It has 4 elements and
6 aspheric surfaces. The focal length is 3.28 mm at f/3.02, with a half field of 32.5 degrees.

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
| 1 | infinity | 0.43 | air | stop |
| 2 | 2.796 | 1.634 | 1.494 / 57.4 | element 1, asphere |
| 3 | -1.163 | 0.324 | air | asphere |
| 4 | -0.456 | 0.7 | 1.591 / 29.9 | element 2, asphere |
| 5 | -2.632 | 0.1 | air | asphere |
| 6 | 0.846 | 1.225 | 1.494 / 57.4 | element 3, asphere |
| 7 | 12.446 | 0.338 | air | asphere |
| 8 | infinity | 1.5 | 1.5168 / 64.2 | element 4 |
| 9 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.086 | -1.1186E-02 | -2.7202E-02 | 2.8928E-02 | -2.3129E-02 |
| 3 | -1.575 | 9.2259E-02 | -2.6806E-01 | 1.0345E-01 | 2.9389E-02 |
| 4 | -2.31 | -1.5993E-01 | -1.0088E-01 | 1.6131E-01 | -2.0008E-02 |
| 5 | 0.477 | -4.1031E-02 | 3.104E-02 | -7.7272E-04 | 0 |
| 6 | -4.061 | 8.7774E-03 | 5.0615E-05 | -8.5303E-04 | 0 |
| 7 | 26.238 | 2.4053E-02 | -7.5315E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.28 | mm | 0.0131 | printed | Example 12 in text.md |
| bf | paraxial focus from the last surface |  | 0.4 | mm | 0.1 | printed | Example 12 in text.md |
| f1 | focal length of lens 1 | surfaces 2 and 3 alone | 1.92 | mm | 0.02 | printed | table 7 in text.md |
| f2 | focal length of lens 2 | surfaces 4 and 5 alone | -1.06 | mm | 0.02 | printed | table 7 in text.md |
| f3 | focal length of lens 3 | surfaces 6 and 7 alone | 1.78 | mm | 0.02 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The flat plate in front of the sensor is given as "glass" without numbers; 1.5168 / 64.2 (BK7) is
  used here.
- The paraxial image lies 0.381 mm behind the plate, the printed distance 0.4 mm is that of the
  sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
