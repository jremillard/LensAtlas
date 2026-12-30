# Zoom lens, 7 elements, 1 to 2.97 mm, f/2.85 to 5.43

- lens: US6934092B1/example-6
- source: US6934092B1
- example: Numerical example 6 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.97
- f_number: 2.85 to 5.43
- half_field_deg: 33.05 to 12.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 7 elements and 2 aspheric surfaces. The focal length is 1 to 2.97 mm at f/2.85 to
5.43, with a half field of 33.05 to 12.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d9 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.85 | 33.05 | 2.72 | 1.66 | 0.53 | 0.5266594 |
| 2 | 2.53 | not given | not given | 0.54 | 0.5 | 1.6 | 0.5262777 |
| 3 | 2.97 | 5.43 | 12.35 | 0.43 | 0.29 | 1.91 | 0.5200551 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.187 | 0.4 | 1.84666 / 23.8 | element 1 |
| 2 | -26.411 | 0.05 | air |  |
| 3 | 4.823 | 0.27 | 1.772499 / 49.6 | element 2 |
| 4 | 1.788 | 0.31 | air |  |
| 5 | 3.037 | 0.21 | 1.693501 / 53.2 | element 3 |
| 6 | 1.324 | 0.63 | air |  |
| 7 | 1.532 | 0.4 | 1.698947 / 30.1 | element 4 |
| 8 | 1.934 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 1.124 | 0.69 | 1.583126 / 59.4 | element 5, asphere |
| 11 | -2.052 | 0.04 | air |  |
| 12 | -32.29 | 0.72 | 1.805181 / 25.4 | element 6 |
| 13 | 1.742 | d13 | air | asphere |
| 14 | infinity | 0.82 | 1.51633 / 64.2 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.382272 | -5.51425E-02 | -2.71024E-02 | -6.56724E-02 | 4.65365E-02 |
| 13 | 4.61127 | 9.79659E-02 | 2.47713E-01 | -3.7365E-01 | -7.28627E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical example 6 in text.md |
| f_2 | focal length | position 2 | 2.53 | mm | 0.0101 | printed | Numerical example 6 in text.md |
| f_3 | focal length | position 3 | 2.97 | mm | 0.0119 | printed | Numerical example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -3.73650E+01 for A8 of surface 13. It is -3.73650E-01: with it the light over
  the whole field is sharp at the middle and long positions (0.0003 of the shortest focal length),
  as printed it is spread more than a hundred times as wide.
- At the wide end the light is sharp on the axis, but from about half of the field on it is spread.
  Example 7, a similar lens, behaves the same way, so the printed numbers are kept.
- All lengths are given for a shortest focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
