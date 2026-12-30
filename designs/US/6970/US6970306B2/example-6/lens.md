# Phone camera lens of three aspheric lenses with the stop in front, 3.83 mm, f/2.55, example 6

- lens: US6970306B2/example-6
- source: US6970306B2
- example: Example 6 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2.55
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Seiko Epson Corporation from the patent "Imaging lens". It has 4 elements and
4 aspheric surfaces. The focal length is 3.83 mm at f/2.55, with a half field of 32.5 degrees.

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
| 1 | infinity | 0.1 | air | stop |
| 2 | 2.936 | 2.058 | 1.747 / 49.3 | element 1, asphere |
| 3 | -5.997 | 0.323 | air | asphere |
| 4 | -1.526 | 0.8 | 1.935 / 20.9 | element 2 |
| 5 | -3.108 | 0.1 | air |  |
| 6 | 2.247 | 1.474 | 1.533 / 55.3 | element 3, asphere |
| 7 | 4.186 | 0.296 | air | asphere |
| 8 | infinity | 0.55 | 1.5168 / 64.2 | element 4 |
| 9 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.66 | -8.8836E-03 | -5.7558E-03 | 1.4681E-02 | -1.3476E-02 |
| 3 | -4.691 | -1.0595E-01 | 6.2849E-02 | -6.1002E-02 | 1.6064E-02 |
| 6 | -23.521 | 8.8784E-02 | -1.1321E-01 | 5.3276E-02 | -1.2695E-02 |
| 7 | -8.25 | 3.7613E-03 | 2.3259E-04 | -2.6444E-03 | 3.0056E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | Example 6 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.1 | printed | Example 6 in text.md |
| f1 | focal length of lens 1 | surfaces 2 and 3 alone | 2.93 | mm | 0.0293 | printed | table 7 in text.md |
| f2 | focal length of lens 2 | surfaces 4 and 5 alone | -4.24 | mm | 0.0424 | printed | table 7 in text.md |
| f3 | focal length of lens 3 | surfaces 6 and 7 alone | 7.2 | mm | 0.072 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The flat plate in front of the sensor is given as "glass" without numbers; 1.5168 / 64.2 (BK7) is
  used here.
- The paraxial image lies 0.475 mm behind the plate, the printed distance 0.5 mm is that of the
  sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
