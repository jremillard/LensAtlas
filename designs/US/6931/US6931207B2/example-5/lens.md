# Zoom lens, 14 elements, 1 to 6.72 mm, f/2.45 to 3.61

- lens: US6931207B2/example-5
- source: US6931207B2
- example: Example 5 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 6.72
- f_number: 2.45 to 3.61
- half_field_deg: 37.1 to 6.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera having the same".
It has 14 elements and 3 aspheric surfaces. The focal length is 1 to 6.72 mm at f/2.45 to 3.61, with
a half field of 37.1 to 6.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- All lengths are given for a shortest focal length of 1.
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.45 | 37.1 | 0.2 | 2.98 | 0.4 | 1.083342 |
| 2 | 2.29 | not given | not given | 2.1 | 1.35 | 1.76 | 1.115076 |
| 3 | 6.72 | 3.61 | 6.4 | 4.48 | 0.35 | 3.63 | 0.7049206 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.366 | 0.24 | 1.84666 / 23.9 | element 1 |
| 2 | 5.35 | 0.72 | 1.603112 / 60.6 | element 2 |
| 3 | 51.245 | 0.03 | air |  |
| 4 | 6.215 | 0.43 | 1.603112 / 60.6 | element 3 |
| 5 | 19.963 | d5 | air |  |
| 6 | 8.195 | 0.15 | 1.772499 / 49.6 | element 4 |
| 7 | 1.304 | 0.62 | air |  |
| 8 | -8.12 | 0.12 | 1.712995 / 53.9 | element 5 |
| 9 | 2.792 | 0.18 | air |  |
| 10 | 4.16 | 0.43 | 1.84666 / 23.9 | element 6, asphere |
| 11 | -3.386 | 0.06 | air | asphere |
| 12 | -2.239 | 0.12 | 1.882997 / 40.8 | element 7 |
| 13 | -6.742 | d13 | air |  |
| 14 | infinity | 0.11 | air | stop |
| 15 | 1.445 | 0.54 | 1.7433 / 49.3 | element 8, asphere |
| 16 | -17.513 | 0.54 | 1.647689 / 33.8 | element 9 |
| 17 | 1.293 | 0.19 | air |  |
| 18 | 10.929 | 0.11 | 1.60342 / 38 | element 10 |
| 19 | 1.366 | 0.62 | 1.496999 / 81.5 | element 11 |
| 20 | -3.616 | 0.27 | air |  |
| 21 | 2.461 | 0.41 | 1.43387 / 95.1 | element 12 |
| 22 | -19.494 | d22 | air |  |
| 23 | 3.253 | 0.38 | 1.772499 / 49.6 | element 13 |
| 24 | -12.739 | 0.12 | 1.84666 / 23.9 | element 14 |
| 25 | 28.016 | 0.27 | air |  |
| 26 | infinity | 0.32 | 1.51633 / 64.1 | filter |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -2.5135 | 2.56313E-02 | -8.9716E-03 | 3.53085E-03 | -1.09185E-02 |
| 11 | 1.3439 | 8.55219E-04 | -8.88809E-03 | -2.99691E-03 | -5.04686E-03 |
| 15 | -0.468634 | -7.76638E-03 | 7.44966E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.01 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 2.29 | mm | 0.025 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 6.72 | mm | 0.11 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed with two or three decimals for a focal length of 1, so the focal lengths
  follow within 1.5 % only; the light is sharp at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
