# Phone camera lens of three aspheric lenses with the stop in front, 3.93 mm, f/2.7, example 9

- lens: US6970306B2/example-9
- source: US6970306B2
- example: Example 9 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: 2.7
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Seiko Epson Corporation from the patent "Imaging lens". It has 4 elements and
6 aspheric surfaces. The focal length is 3.93 mm at f/2.7, with a half field of 32.5 degrees.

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
| 1 | infinity | 0.101 | air | stop |
| 2 | 4.917 | 0.96 | 1.533 / 55.3 | element 1, asphere |
| 3 | -2.751 | 0.278 | air | asphere |
| 4 | -1.782 | 0.8 | 1.935 / 20.9 | element 2, asphere |
| 5 | -3.437 | 0.1 | air | asphere |
| 6 | 1.388 | 1.2 | 1.533 / 55.3 | element 3, asphere |
| 7 | 1.617 | 1.354 | air | asphere |
| 8 | infinity | 0.55 | 1.5168 / 64.2 | element 4 |
| 9 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -32.376 | -4.8001E-02 | -6.4167E-02 | 0 | 0 |
| 3 | 0 | -1.3043E-01 | 4.2167E-02 | 0 | 0 |
| 4 | -7.014 | 5.2237E-03 | 7.0982E-03 | 8.0073E-02 | -4.7735E-02 |
| 5 | -4.112 | 2.0779E-02 | 2.3514E-02 | 1.2526E-03 | 0 |
| 6 | -4.035 | 1.491E-02 | -9.5861E-03 | 1.8989E-03 | 0 |
| 7 | -1.553 | -2.2334E-02 | 4.1634E-04 | 6.7091E-04 | -7.0422E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | Example 9 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.1 | printed | Example 9 in text.md |
| f1 | focal length of lens 1 | surfaces 2 and 3 alone | 3.46 | mm | 0.0346 | printed | table 7 in text.md |
| f2 | focal length of lens 2 | surfaces 4 and 5 alone | -5.16 | mm | 0.0516 | printed | table 7 in text.md |
| f3 | focal length of lens 3 | surfaces 6 and 7 alone | 6.52 | mm | 0.0652 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The flat plate in front of the sensor is given as "glass" without numbers; 1.5168 / 64.2 (BK7) is
  used here.
- The paraxial image lies 0.497 mm behind the plate, the printed distance 0.5 mm is that of the
  sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
