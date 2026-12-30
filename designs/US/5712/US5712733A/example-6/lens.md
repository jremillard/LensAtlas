# Zoom lens, 10 elements, 1 to 11.73 mm, f/1.75 to 2

- lens: US5712733A/example-6
- source: US5712733A
- example: Numerical Example 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.73
- f_number: 1.75 to 2
- half_field_deg: 31.4 to 3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 1 aspheric surface. The focal length is 1 to 11.73 mm at f/1.75 to 2, with a half field
of 31.4 to 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.75 | 31.4 | 0.25 | 4.87 | 1.35 | 1.091224 |
| 2 | 5.14 | not given | not given | 3.97 | 1.14 | 0.6 | 1.83822 |
| 3 | 11.73 | 2 | 3 | 5.02 | 0.09 | 1.41 | 1.036547 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.151 | 0.32 | 1.84666 / 23.8 | element 1 |
| 2 | 6.22 | 1.45 | 1.603112 / 60.7 | element 2 |
| 3 | -55.183 | 0.05 | air |  |
| 4 | 5.339 | 0.76 | 1.712995 / 53.8 | element 3 |
| 5 | 13.776 | d5 | air |  |
| 6 | 8.992 | 0.15 | 1.882997 / 40.8 | element 4 |
| 7 | 1.59 | 0.66 | air |  |
| 8 | -2.941 | 0.15 | 1.772499 / 49.6 | element 5 |
| 9 | 2.718 | 0.21 | air |  |
| 10 | 3.382 | 0.45 | 1.84666 / 23.8 | element 6 |
| 11 | -11.996 | d11 | air |  |
| 12 | infinity | 0.77 | air | stop |
| 13 | 3.619 | 0.95 | 1.603112 / 60.7 | element 7, asphere |
| 14 | -5.387 | 0.14 | air |  |
| 15 | -2.701 | 0.25 | 1.804 / 46.6 | element 8 |
| 16 | -3.311 | d16 | air |  |
| 17 | 3.079 | 0.17 | 1.84666 / 23.8 | element 9 |
| 18 | 1.463 | 1 | 1.583126 / 59.4 | element 10 |
| 19 | -5.164 | 0.75 | air |  |
| 20 | infinity | 0.87 | 1.51633 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0.7771 | -6.879E-03 | 9.412E-04 | -2.519E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 6 in text.md |
| f_2 | focal length | position 2 | 5.14 | mm | 0.0206 | printed | Numerical Example 6 in text.md |
| f_3 | focal length | position 3 | 11.73 | mm | 0.0469 | printed | Numerical Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficient C (A6) of surface 13 is printed as -9.412e-04. It is taken with a plus sign: the
  light from the middle of the picture then meets within 0.7 instead of 14 thousandths of the focal
  length.
- All lengths are printed for a focal length of 1 at the wide end.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0022 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
