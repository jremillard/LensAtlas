# Zoom lens, 8 elements, 36.2 to 80 mm, f/3.4 to 6.2

- lens: US5424870A/embodiment-8
- source: US5424870A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 80
- f_number: 3.4 to 6.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 8
elements and 9 aspheric surfaces. The focal length is 36.2 to 80 mm at f/3.4 to 6.2. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d13 | d17 |
|---|---|---|---|---|---|
| 1 | 36.2 | 3.4 | 2.6 | 10.458 | 8.943879 |
| 2 | 55 | 4.5 | 7.552 | 4.86 | 22.24067 |
| 3 | 80 | 6.2 | 9.657 | 1.111 | 40.98886 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.023 | 1.5 | 1.76182 / 26.55 | element 1, asphere |
| 2 | 29.931 | 1 | air | asphere |
| 3 | 14.704 | 3.2 | 1.5168 / 64.2 | element 2 |
| 4 | 279.547 | d4 | air | asphere |
| 5 | -62.178 | 1.093 | 1.801 / 46.54 | element 3, asphere |
| 6 | 18.343 | 1.539 | air | asphere |
| 7 | 47.775 | 3.492 | 1.71736 / 29.42 | element 4 |
| 8 | -19.674 | 3.795 | air | asphere |
| 9 | 54.208 | 1.695 | 1.7985 / 22.6 | element 5 |
| 10 | 18.677 | 1.492 | air | asphere |
| 11 | 35.44 | 3.974 | 1.51728 / 69.68 | element 6 |
| 12 | -13.567 | 0 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -19.591 | 2.699 | 1.70055 / 30.11 | element 7, asphere |
| 15 | -16.804 | 3.418 | air |  |
| 16 | -12.269 | 1.799 | 1.67 / 57.07 | element 8, asphere |
| 17 | -180.023 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.2886 | 6.451E-05 | -2.403E-07 | 1.7881E-10 |
| 2 | -6.0772 | 1.0444E-04 | -1.845E-07 | -2.977E-10 |
| 4 | 0.0166 | 8.9692E-06 | -1.5999E-07 | 1.0687E-09 |
| 5 | 2.8252 | -8.4426E-05 | -1.007E-07 | 6.4741E-09 |
| 6 | -0.00315 | 7.4706E-06 | 4.1784E-08 | -9.0999E-10 |
| 8 | 5.1576 | 7.9349E-05 | 3.624E-07 | 2.9227E-08 |
| 10 | -1.71563 | 1.0486E-05 | -7.2196E-08 | -1.7747E-09 |
| 14 | 0.0058 | 2.7663E-05 | -3.3503E-08 | 3.8316E-10 |
| 16 | -0.42389 | -1.3266E-05 | 1.135E-07 | -1.6295E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 80 | mm | 0.32 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is called a "light restricting plate" in the text. It is taken as the stop, as in
  embodiment 9.
- Epsilon in the patent is 1 + K.
- The first list of aspheric terms is headed r16 in the text. It belongs to surface 1: the table
  marks that surface as aspheric, surface 16 has a list of its own, and the numbers are close to
  those of surface 1 in embodiment 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
