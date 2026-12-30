# Phone camera lens of three aspheric lenses with the stop in front, 3.88 mm, f/2.5, example 5

- lens: US6970306B2/example-5
- source: US6970306B2
- example: Example 5 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.5
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Seiko Epson Corporation from the patent "Imaging lens". It has 4 elements and
6 aspheric surfaces. The focal length is 3.88 mm at f/2.5, with a half field of 32.5 degrees.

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
| 1 | infinity | 0.162 | air | stop |
| 2 | 3.783 | 1.438 | 1.56 / 67.3 | element 1, asphere |
| 3 | -2.512 | 0.864 | air | asphere |
| 4 | -1.076 | 0.743 | 1.935 / 20.9 | element 2, asphere |
| 5 | -2.028 | 0.1 | air | asphere |
| 6 | 2.116 | 1.343 | 1.747 / 49.3 | element 3, asphere |
| 7 | 2.707 | 0.5 | air | asphere |
| 8 | infinity | 0.55 | 1.5168 / 64.2 | element 4 |
| 9 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 2.875 | -3.6795E-02 | -6.5976E-03 | -1.3121E-02 | 4.4209E-03 |
| 3 | 0 | -1.7428E-02 | -1.425E-02 | 7.3658E-03 | -1.786E-03 |
| 4 | -4.439 | -1.0134E-01 | 1.0158E-01 | -2.8541E-02 | 3.0232E-03 |
| 5 | -0.971 | 1.7402E-02 | 1.1071E-02 | 2.5044E-03 | 0 |
| 6 | -9.853 | -1.7358E-02 | -2.6831E-03 | 3.4205E-04 | 0 |
| 7 | -9.04 | -1.6385E-03 | -6.2622E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.1 | printed | Example 5 in text.md |
| f1 | focal length of lens 1 | surfaces 2 and 3 alone | 2.94 | mm | 0.0294 | printed | table 7 in text.md |
| f2 | focal length of lens 2 | surfaces 4 and 5 alone | -3.93 | mm | 0.0393 | printed | table 7 in text.md |
| f3 | focal length of lens 3 | surfaces 6 and 7 alone | 6.57 | mm | 0.0657 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The flat plate in front of the sensor is given as "glass" without numbers; 1.5168 / 64.2 (BK7) is
  used here.
- The paraxial image lies 0.471 mm behind the plate, the printed distance 0.5 mm is that of the
  sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
