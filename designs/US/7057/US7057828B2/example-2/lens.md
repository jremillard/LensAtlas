# Zoom lens, 13 elements, 1 to 15.79 mm, f/1.85 to 3.49

- lens: US7057828B2/example-2
- source: US7057828B2
- example: Numerical example 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 15.79
- f_number: 1.85 to 3.49
- half_field_deg: 21.65 to 1.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 13 elements and 2
aspheric surfaces. The focal length is 1 to 15.79 mm at f/1.85 to 3.49, with a half field of 21.65
to 1.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 21.65 | 0.12 | 4.36 | 1.57 | 0.59 | 1.135438 |
| 2 | 7.47 | not given | not given | 3.65 | 0.84 | 0.39 | 1.77 | 1.129508 |
| 3 | 15.79 | 3.49 | 1.45 | 4.32 | 0.16 | 1.95 | 0.21 | 1.125978 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.171 | 0.28 | 1.84666 / 23.9 | element 1 |
| 2 | 4.985 | 1 | 1.603112 / 60.6 | element 2 |
| 3 | -82.248 | 0.05 | air |  |
| 4 | 4.772 | 0.69 | 1.772499 / 49.6 | element 3 |
| 5 | 13.859 | d5 | air |  |
| 6 | 9.431 | 0.14 | 1.834807 / 42.7 | element 4 |
| 7 | 1.159 | 0.69 | air |  |
| 8 | -3.129 | 0.14 | 1.804 / 46.6 | element 5 |
| 9 | 7.28 | 0.1 | air |  |
| 10 | 2.761 | 0.47 | 1.84666 / 23.9 | element 6 |
| 11 | -4.744 | 0 | 1.84666 / 23.9 | element 7 |
| 12 | -4.744 | 0.13 | 1.834807 / 42.7 | element 8 |
| 13 | 8.175 | d13 | air |  |
| 14 | 2.435 | 0.46 | 1.73077 / 40.5 | element 9, asphere |
| 15 | 13.215 | 0.39 | air |  |
| 16 | infinity | 0.51 | air | stop |
| 17 | 6.152 | 0.13 | 1.84666 / 23.9 | element 10 |
| 18 | 1.731 | 0.75 | 1.51633 / 58.3 | element 11 |
| 19 | -9.116 | d19 | air |  |
| 20 | 2.939 | 0.4 | 1.6935 / 53.2 | element 12, asphere |
| 21 | -6.942 | 0.13 | 1.84666 / 23.9 | element 13 |
| 22 | -34.816 | d22 | air |  |
| 23 | infinity | 0.76 | 1.51633 / 64.1 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | -1.57942 | 5.38617E-03 | 9.16238E-04 | 2.66834E-04 | -1.30429E-03 | 6.04124E-04 |
| 20 | -4.09278 | 1.65647E-02 | -9.09464E-03 | 6.17476E-03 | 1.4163E-02 | -2.18714E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical example 2 in text.md |
| f_2 | focal length | position 2 | 7.47 | mm | 0.0299 | printed | Numerical example 2 in text.md |
| f_3 | focal length | position 3 | 15.79 | mm | 0.0632 | printed | Numerical example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to a focal length of 1 at the wide-angle end. Its spaces have two decimals, so
  the longest focal length is off by up to 0.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
