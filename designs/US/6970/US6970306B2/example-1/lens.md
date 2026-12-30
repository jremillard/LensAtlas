# Phone camera lens of three aspheric lenses with the stop in front, 3.28 mm, f/2.74, example 1

- lens: US6970306B2/example-1
- source: US6970306B2
- example: Example 1 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.28
- f_number: 2.74
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Seiko Epson Corporation from the patent "Imaging lens". It has 4 elements and
6 aspheric surfaces. The focal length is 3.28 mm at f/2.74, with a half field of 32.5 degrees.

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
| 2 | 2.769 | 1.261 | 1.533 / 55.3 | element 1, asphere |
| 3 | -1.702 | 0.528 | air | asphere |
| 4 | -0.764 | 0.7 | 1.935 / 20.9 | element 2, asphere |
| 5 | -1.699 | 0.1 | air | asphere |
| 6 | 1.177 | 0.99 | 1.533 / 55.3 | element 3, asphere |
| 7 | 1.944 | 0.526 | air | asphere |
| 8 | infinity | 0.55 | 1.5168 / 64.2 | element 4 |
| 9 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 5.362 | -7.3826E-02 | -5.0942E-02 | 9.6256E-03 | -2.3069E-02 |
| 3 | -0.61 | 1.0463E-02 | -8.2613E-02 | 7.6919E-02 | -2.3103E-02 |
| 4 | -3.801 | -1.7693E-01 | 2.36E-01 | -7.567E-02 | 5.8149E-03 |
| 5 | -0.864 | 3.17E-02 | 1.7762E-02 | 7.3159E-03 | 0 |
| 6 | -4.765 | -2.91E-02 | -3.9565E-03 | -6.4199E-04 | 0 |
| 7 | -5.481 | -2.5241E-02 | -3.7595E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.28 | mm | 0.0131 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.1 | printed | Example 1 in text.md |
| f1 | focal length of lens 1 | surfaces 2 and 3 alone | 2.19 | mm | 0.0219 | printed | table 7 in text.md |
| f2 | focal length of lens 2 | surfaces 4 and 5 alone | -2.33 | mm | 0.0233 | printed | table 7 in text.md |
| f3 | focal length of lens 3 | surfaces 6 and 7 alone | 3.86 | mm | 0.0386 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The flat plate in front of the sensor is given as "glass" without numbers; 1.5168 / 64.2 (BK7) is
  used here.
- The paraxial image lies 0.489 mm behind the plate, the printed distance 0.5 mm is that of the
  sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
