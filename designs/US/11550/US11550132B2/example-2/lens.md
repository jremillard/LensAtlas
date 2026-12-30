# Projection zoom lens, 12 elements, 5.8 mm, f/2

- lens: US11550132B2/example-2
- source: US11550132B2
- example: Example 2, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 5.8
- f_number: 2
- half_field_deg: 68.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection optical system and projector". It
has 12 elements with 4 aspheric surfaces. The focal length is 5.8 mm at f/2, with a half field of
68.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d22 | object distance |
|---|---|---|---|---|---|
| 1 | 5.8 | 2 | 68.5 | 3.06 | 500 |
| 2 | 5.8 | 2 | 68.5 | 3.03 | 1000 |
| 3 | 5.8 | 2 | 68.5 | 3.1 | 300 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.643 | 2.4 | 1.91082 / 35.3 |  |
| 2 | 23.151 | 7.63 | air |  |
| 3 | 31.295 | 1.8 | 1.816 / 46.6 |  |
| 4 | 16.762 | 8 | air |  |
| 5 | 56.489 | 2 | 1.62041 / 60.3 |  |
| 6 | 17.145 | 2 | air |  |
| 7 | 22.999 | 3 | 1.53116 / 56.0 | asphere |
| 8 | 14.719 | 24.38 | air | asphere |
| 9 | 88.189 | 5.6 | 1.59551 / 39.2 |  |
| 10 | -13.469 | 1.4 | 1.744 / 44.8 |  |
| 11 | -56.013 | 8 | air |  |
| 12 | 84.722 | 3.2 | 1.84666 / 23.8 |  |
| 13 | -84.972 | 0.71 | air |  |
| 14 | infinity | 15 | air | stop |
| 15 | -184.909 | 3.5 | 1.82115 / 24.1 | asphere |
| 16 | -17.441 | 0.2 | air | asphere |
| 17 | -27.278 | 1.3 | 1.84666 / 23.8 |  |
| 18 | 15.804 | 9.23 | 1.497 / 81.5 |  |
| 19 | -15.804 | 1.2 | 1.7552 / 27.5 |  |
| 20 | -25.773 | 0.2 | air |  |
| 21 | 66.036 | 9.42 | 1.48749 / 70.2 |  |
| 22 | -19.663 | d22 | air |  |
| 23 | infinity | 23 | 1.51633 / 64.1 | plane plate |
| 24 | infinity | 3.02 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 1.4213E-04 | -6.5842E-07 | 2.5622E-09 | -7.4638E-12 | -1.8508E-15 |
| 8 | -0.6414 | 9.2467E-05 | -8.4732E-07 | 5.8566E-10 | 0 | 0 |
| 15 | -0.595 | -2.6157E-05 | -1.095E-07 | -3.5277E-11 | 0 | 0 |
| 16 | -1.3452 | -4.1759E-06 | -8.696E-08 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.0232 | printed | Table 4 |
| f_2 | focal length | position 2 | 5.8 | mm | 0.0232 | printed | Table 4 |
| f_3 | focal length | position 3 | 5.8 | mm | 0.0232 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Strong distortion on purpose: the text gives -34.8 % at the edge.
- The three positions are the picture distances 500, 1000 and 300 mm (standard, far, near); the lens
  is focused by the changing space. The focal length is printed for the first one.
- The table was read by an AI from the text of the patent and traced before it was taken.
