# Zoom lens, 12 elements, 1 to 22.3 mm, f/1.65 to 3.91

- lens: US6751028B1/example-1
- source: US6751028B1
- example: Numerical Example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 22.3
- f_number: 1.65 to 3.91
- half_field_deg: 28.8 to 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus using the
same". It has 12 elements and 2 aspheric surfaces. The focal length is 1 to 22.3 mm at f/1.65 to
3.91, with a half field of 28.8 to 1.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.8 | 0.17 | 5.95 | 2.85 | 0.73 | 0.9603415 |
| 2 | 8.95 | not given | not given | 4.79 | 1.33 | 1.17 | 2.42 | 0.9484405 |
| 3 | 22.3 | 3.91 | 1.4 | 5.67 | 0.45 | 3.27 | 0.32 | 0.9357132 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.212 | 0.32 | 1.84666 / 23.8 | element 1 |
| 2 | 6.058 | 1.22 | 1.603112 / 60.6 | element 2 |
| 3 | -82.529 | 0.05 | air |  |
| 4 | 5.587 | 0.68 | 1.696797 / 55.5 | element 3 |
| 5 | 14.317 | d5 | air |  |
| 6 | 7.675 | 0.2 | 1.834 / 37.2 | element 4 |
| 7 | 1.241 | 0.66 | air |  |
| 8 | -4.048 | 0.17 | 1.834807 / 42.7 | element 5 |
| 9 | 6.949 | 0.07 | air |  |
| 10 | 2.501 | 0.67 | 1.84666 / 23.8 | element 6 |
| 11 | -3.408 | 0.04 | air |  |
| 12 | -2.782 | 0.17 | 1.804 / 46.6 | element 7 |
| 13 | 6.6 | d13 | air |  |
| 14 | infinity | 0.15 | air | stop |
| 15 | 2.129 | 1.05 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -6.481 | 0.05 | air | asphere |
| 17 | 3.123 | 0.2 | 1.84666 / 23.8 | element 9 |
| 18 | 1.807 | d18 | air |  |
| 19 | 3.092 | 0.68 | 1.51633 / 64.1 | element 10 |
| 20 | -2.037 | 0.17 | 1.805181 / 25.4 | element 11 |
| 21 | -3.768 | d21 | air |  |
| 22 | infinity | 0.81 | 1.51633 / 64.2 | filter or cover glass, element 12 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | -2.95062 | 2.77965E-02 | -4.26812E-03 | -3.5454E-04 | 1.02158E-03 | -3.32079E-04 |
| 16 | -16.1171 | 4.17705E-03 | -2.13701E-03 | 2.19892E-03 | -8.75276E-04 | 2.08033E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 8.95 | mm | 0.0358 | printed | Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 22.3 | mm | 0.0892 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last coefficient of surface 16 is printed as a second "E = 2.08033e-05". It is F, the term of
  the 12th power.
- The patent gives all lengths relative to the shortest focal length.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0012 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
