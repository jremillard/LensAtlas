# Miniature camera lens, 3 elements, 4.057 mm, f/2.8

- lens: US6927927B2/example-15
- source: US6927927B2
- example: Example 15 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.057
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 3 elements
and 6 aspheric surfaces. The focal length is 4.057 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.887 | 1.137 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 50.974 | 0.745 | air | asphere |
| 3 | infinity | 0.5 | air | stop |
| 4 | -3.04 | 1.696 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -1.374 | 0.1 | air | asphere |
| 6 | 1.971 | 0.7 | 1.5834 / 30.23 | element 3, asphere |
| 7 | 1.157 | 1 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.6779026 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.7782 | 6.1057E-03 | 1.4542E-03 | -4.9868E-04 | 1.6539E-04 |
| 2 | 15 | 6.122E-03 | -7.5168E-04 | 1.5948E-03 | -1.7231E-05 |
| 4 | -0.15567 | 6.1538E-03 | -2.1453E-01 | 3.0585E-01 | -2.0991E-01 |
| 5 | -0.63493 | -4.4642E-02 | 1.2082E-02 | 8.8202E-03 | -5.6296E-03 |
| 6 | -3 | -1.4745E-01 | 3.2555E-02 | 4.3398E-03 | -2.272E-03 |
| 7 | -2.9045 | -9.7978E-02 | 2.3732E-02 | -2.5696E-03 | -4.0956E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.057 | mm | 0.0162 | printed | Example 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.0012 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
