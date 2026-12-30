# Phone camera lens of three aspheric lenses with the stop in front, 3.28 mm, f/2.75, example 2

- lens: US6970306B2/example-2
- source: US6970306B2
- example: Example 2 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.28
- f_number: 2.75
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Seiko Epson Corporation from the patent "Imaging lens". It has 4 elements and
6 aspheric surfaces. The focal length is 3.28 mm at f/2.75, with a half field of 32.5 degrees.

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
| 1 | infinity | 0.245 | air | stop |
| 2 | 3.452 | 1.274 | 1.533 / 55.3 | element 1, asphere |
| 3 | -1.426 | 0.504 | air | asphere |
| 4 | -0.683 | 0.7 | 1.935 / 20.9 | element 2, asphere |
| 5 | -1.622 | 0.1 | air | asphere |
| 6 | 1.182 | 0.897 | 1.533 / 55.3 | element 3, asphere |
| 7 | 2.813 | 0.381 | air | asphere |
| 8 | infinity | 1.5 | 1.5443 / 69.6 | element 4 |
| 9 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 7.259 | -7.2313E-02 | -3.4592E-02 | -3.5803E-03 | -5.7549E-03 |
| 3 | -0.966 | 2.4995E-02 | -9.0525E-02 | 8.4082E-02 | -2.411E-02 |
| 4 | -3.15 | -1.802E-01 | 2.3327E-01 | -7.1303E-02 | 4.9074E-03 |
| 5 | -0.659 | 2.1339E-02 | 2.1011E-02 | 2.6381E-03 | 0 |
| 6 | -4.883 | -2.093E-02 | -4.3335E-03 | -7.9044E-04 | 0 |
| 7 | -1.166 | -4.0212E-02 | -9.7669E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.28 | mm | 0.0131 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 0.4 | mm | 0.1 | printed | Example 2 in text.md |
| f1 | focal length of lens 1 | surfaces 2 and 3 alone | 2.08 | mm | 0.0208 | printed | table 7 in text.md |
| f2 | focal length of lens 2 | surfaces 4 and 5 alone | -1.97 | mm | 0.02 | printed | table 7 in text.md |
| f3 | focal length of lens 3 | surfaces 6 and 7 alone | 3.21 | mm | 0.0321 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The flat plate in front of the sensor is given as "quartz" without numbers; 1.5443 / 69.6 (quartz)
  is used here.
- The paraxial image lies 0.371 mm behind the plate, the printed distance 0.4 mm is that of the
  sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
