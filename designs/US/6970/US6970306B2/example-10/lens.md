# Phone camera lens of three aspheric lenses with the stop in front, 3.3 mm, f/2.79, example 10

- lens: US6970306B2/example-10
- source: US6970306B2
- example: Example 10 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 2.79
- half_field_deg: 31.9
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Seiko Epson Corporation from the patent "Imaging lens". It has 4 elements and
6 aspheric surfaces. The focal length is 3.3 mm at f/2.79, with a half field of 31.9 degrees.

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
- Half field: 31.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.515 | air | stop |
| 2 | 3.214 | 1.737 | 1.81 / 39.6 | element 1, asphere |
| 3 | -1.104 | 0.137 | air | asphere |
| 4 | -0.621 | 0.883 | 1.935 / 20.9 | element 2, asphere |
| 5 | -2.247 | 0.303 | air | asphere |
| 6 | 1.429 | 1.098 | 1.533 / 55.3 | element 3, asphere |
| 7 | 2.515 | 0.476 | air | asphere |
| 8 | infinity | 0.55 | 1.5168 / 64.2 | element 4 |
| 9 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.977 | 2.7064E-03 | -1.6052E-02 | 0 | 0 |
| 3 | -4.088 | 3.8682E-02 | -2.0943E-01 | 1.4204E-01 | -2.0289E-02 |
| 4 | -2.936 | -5.9906E-02 | -2.0033E-03 | 3.0355E-02 | 1.2816E-03 |
| 5 | -8.182 | -4.4737E-02 | 3.359E-02 | -3.1192E-03 | 0 |
| 6 | -5.441 | -4.9849E-02 | -3.0238E-03 | -2.0829E-03 | 0 |
| 7 | -2.687 | -3.8208E-02 | -7.8511E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.0132 | printed | Example 10 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.1 | printed | Example 10 in text.md |
| f1 | focal length of lens 1 | surfaces 2 and 3 alone | 1.24 | mm | 0.02 | printed | table 7 in text.md |
| f2 | focal length of lens 2 | surfaces 4 and 5 alone | -1.24 | mm | 0.02 | printed | table 7 in text.md |
| f3 | focal length of lens 3 | surfaces 6 and 7 alone | 4.59 | mm | 0.0459 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The flat plate in front of the sensor is given as "glass" without numbers; 1.5168 / 64.2 (BK7) is
  used here.
- The paraxial image lies 0.492 mm behind the plate, the printed distance 0.5 mm is that of the
  sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
