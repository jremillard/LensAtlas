# Zoom lens for video cameras, 11 elements, 3.6 to 80.96 mm, f/1.65 to 3.6

- lens: US6476977B1/example-2
- source: US6476977B1
- example: Numerical example 2, in text.md
- type: zoom lens for video cameras
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 80.96
- f_number: 1.65 to 3.6
- half_field_deg: 29.05 to 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for video cameras by Canon Kabushiki Kaisha from the patent "Zoom lens and optical
apparatus". It has 11 elements and 2 aspheric surfaces. The focal length is 3.6 to 80.96 mm at
f/1.65 to 3.6, with a half field of 29.05 to 1.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 3.6 | 1.65 | 29.05 | 0.7 | 20.34 | 9.65 | 3.094401 |
| 2 | 13.49 | not given | not given | 12.07 | 8.98 | 4.81 | 7.927999 |
| 3 | 80.96 | 3.6 | 1.6 | 19.34 | 1.71 | 11.19 | 1.51631 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.27 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 20.378 | 4.8 | 1.696797 / 55.5 | element 2 |
| 3 | 1106.334 | 0.15 | air |  |
| 4 | 20.679 | 2.6 | 1.772499 / 49.6 | element 3 |
| 5 | 51.393 | d5 | air |  |
| 6 | 19.78 | 0.7 | 1.882997 / 40.8 | element 4 |
| 7 | 4.567 | 2.81 | air |  |
| 8 | -14.203 | 0.6 | 1.834807 / 42.7 | element 5 |
| 9 | 24.982 | 0.2 | air |  |
| 10 | 8.742 | 2.6 | 1.84666 / 23.9 | element 6 |
| 11 | -13.932 | 0.23 | air |  |
| 12 | -9.428 | 0.6 | 1.804 / 46.6 | element 7 |
| 13 | 23.567 | d13 | air |  |
| 14 | infinity | 0.7 | air | stop |
| 15 | 8.168 | 3.72 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -23.701 | 0.15 | air | asphere |
| 17 | 11.589 | 0.7 | 1.84666 / 23.9 | element 9 |
| 18 | 7.067 | d18 | air |  |
| 19 | 12.208 | 3 | 1.51633 / 64.1 | element 10 |
| 20 | -6.973 | 0.6 | 1.805181 / 25.4 | element 11 |
| 21 | -12.592 | 2.71 | air |  |
| 22 | infinity | 4 | 1.51633 / 64.2 | glass block |
| 23 | infinity | 0 | air |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -5.05661 | 1.05132E-03 | -3.01859E-05 | 8.62996E-07 | -1.06064E-08 |
| 16 | -3.21159 | 3.00621E-04 | -1.04283E-05 | 5.07044E-07 | -8.77225E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.018 | printed | Numerical example 2, in text.md |
| f_2 | focal length | position 2 | 13.49 | mm | 0.018 | printed | Numerical example 2, in text.md |
| f_3 | focal length | position 3 | 80.96 | mm | 0.018 | printed | Numerical example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** aspheric term C of surface 16 from -1.04283e-06 to -1.04283e-05. As
  printed, the axis rays at f/1.65 miss each other by 9.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
