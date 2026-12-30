# Phone camera lens of three aspheric lenses with the stop in front, 3.89 mm, f/2.49, example 8

- lens: US6970306B2/example-8
- source: US6970306B2
- example: Example 8 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 2.49
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Seiko Epson Corporation from the patent "Imaging lens". It has 4 elements and
4 aspheric surfaces. The focal length is 3.89 mm at f/2.49, with a half field of 32.5 degrees.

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
| 1 | infinity | 0.287 | air | stop |
| 2 | 2.096 | 1.7 | 1.533 / 55.3 | element 1 |
| 3 | -5.9 | 0.411 | air |  |
| 4 | -1.044 | 0.8 | 1.935 / 20.9 | element 2, asphere |
| 5 | -1.842 | 0.1 | air | asphere |
| 6 | 1.674 | 1.2 | 1.533 / 55.3 | element 3, asphere |
| 7 | 2.365 | 0.653 | air | asphere |
| 8 | infinity | 0.55 | 1.5168 / 64.2 | element 4 |
| 9 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -3.331 | -7.51E-02 | 4.9618E-02 | -2.2415E-03 | -3.3791E-03 |
| 5 | -1.809 | 5.4701E-03 | 6.4511E-03 | 2.7194E-03 | 0 |
| 6 | -4.658 | -4.0256E-03 | -1.5632E-03 | 1.1699E-04 | 0 |
| 7 | -5.171 | -6.3851E-03 | -1.3832E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | Example 8 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.1 | printed | Example 8 in text.md |
| f1 | focal length of lens 1 | surfaces 2 and 3 alone | 3.13 | mm | 0.0313 | printed | table 7 in text.md |
| f2 | focal length of lens 2 | surfaces 4 and 5 alone | -5 | mm | 0.05 | printed | table 7 in text.md |
| f3 | focal length of lens 3 | surfaces 6 and 7 alone | 6.7 | mm | 0.067 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The flat plate in front of the sensor is given as "glass" without numbers; 1.5168 / 64.2 (BK7) is
  used here.
- The paraxial image lies 0.499 mm behind the plate, the printed distance 0.5 mm is that of the
  sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
