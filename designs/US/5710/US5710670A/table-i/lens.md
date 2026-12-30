# Zoom lens, 2 elements, 21 to 35 mm, f/8.5 to 11.4

- lens: US5710670A/table-i
- source: US5710670A
- example: Table I in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21 to 35
- f_number: 8.5 to 11.4
- half_field_deg: 45.85 to 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 2
elements and 2 aspheric surfaces. The focal length is 21 to 35 mm at f/8.5 to 11.4, with a half
field of 45.85 to 31.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 21 | 8.5 | 45.85 | 15.36 | 24.28 |
| 2 | 29.73 | 10 | 36.05 | 7.53 | 29.10765 |
| 3 | 35 | 11.4 | 31.7 | 4.69 | 32.02741 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.31 | 1.5 | 1.49116 / 57.6 | element 1 |
| 2 | 13.333 | d2 | air |  |
| 3 | 5.258 | 4.499 | 1.49116 / 57.6 | element 2, asphere |
| 4 | 9.628 | d4 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.26458 | -2.2457E-05 | 8.3591E-05 | -7.4073E-06 | 3.4929E-07 |
| 4 | 4.53346 | -5.6536E-04 | 1.8961E-03 | -1.0037E-03 | 1.906E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21 | mm | 0.084 | printed | Table I in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 24.28 | mm | 0.05 | printed | Table I in text.md |
| f_2 | focal length | position 2 | 29.73 | mm | 0.119 | printed | Table I in text.md |
| f_3 | focal length | position 3 | 35 | mm | 0.14 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent places the stop about 0.7 mm behind the last lens surface.
- The lens forms its image on a curved surface with a radius of -400 mm (concave toward the lens);
  the film is bent.
- The patent prints back focal distances of 30.61 and 33.54 mm at positions 2 and 3; calculated are
  29.11 and 32.03 mm, 1.5 mm less, the thickness of the first lens. The printed total lengths there
  are also the sums without the first lens. At position 1 both numbers agree.
- The table was read by an AI from the text of the patent and traced before it was taken.
