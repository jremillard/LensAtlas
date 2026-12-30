# Pickup lens for a small camera, 4 elements, 3.315 mm, f/3.3

- lens: US7009783B2/table-1
- source: US7009783B2
- example: Table 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.315
- f_number: 3.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Milestone Co., Ltd. from the patent "Pickup lens". It has 4 elements and 6 aspheric
surfaces. The focal length is 3.315 mm at f/3.3.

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
- Field: image heights up to 2.187.
- Image plane: the last thickness is the paraxial focus. The table prints a distance of 1.00 mm
  behind the cover glass.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.72 | 0.72 | 1.53 / 56 | element 1, asphere |
| 2 | -2.53 | 0.35 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | infinity | 0.04 | air |  |
| 5 | 1.46 | 0.81 | 1.53 / 56 | element 2, asphere |
| 6 | -2.7 | 0.27 | air | asphere |
| 7 | -1.23 | 0.63 | 1.583 / 30 | element 3, asphere |
| 8 | 2.38 | 0.036 | air |  |
| 9 | 2.375 | 1.4 | 1.53 / 56 | element 4 |
| 10 | -2.11 | 0.7574 | air | asphere |
| 11 | infinity | 0.6 | 1.523 | cover glass |
| 12 | infinity | 0.9999665 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.104 | 5.22E-03 | 7.91E-03 | -6.954E-03 | 4.333E-03 |
| 2 | 0 | -6.185E-02 | 1.315E-02 | 2.472E-02 | -1.44E-02 |
| 5 | 0 | -5.248E-02 | 2.277E-03 | 7.7E-02 | -3.259E-02 |
| 6 | 0 | 4.753E-02 | 4.6E-02 | -9.776E-03 | 1.911E-02 |
| 7 | 0 | 1.339E-01 | 2.823E-02 | 2.05E-02 | -4.348E-02 |
| 10 | -0.5752 | 5.063E-02 | 4.741E-03 | -2.453E-04 | 6.564E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.315 | mm | 0.0133 | printed | Table 1 in text.md |
| bf | image from the cover glass |  | 1 | mm | 0.01 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the last row of aspheric coefficients beside surface 9. Used here: they belong to
  surface 10. Then the light on the axis is sharp in all four tables (0.02 to 0.05 mm along the axis
  instead of 0.2 to 0.6 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
