# Zoom lens, 12 elements, 1 to 20.01 mm, f/1.85 to 3.57

- lens: US6751028B1/example-6
- source: US6751028B1
- example: Numerical Example 6 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 20.01
- f_number: 1.85 to 3.57
- half_field_deg: 28.75 to 1.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus using the
same". It has 12 elements and 3 aspheric surfaces. The focal length is 1 to 20.01 mm at f/1.85 to
3.57, with a half field of 28.75 to 1.55 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.85 | 28.75 | 0.21 | 5.68 | 2.82 | 0.73 | 0.6966582 |
| 2 | 6.57 | not given | not given | 4.35 | 1.54 | 1.12 | 2.43 | 0.6914961 |
| 3 | 20.01 | 3.57 | 1.55 | 5.51 | 0.37 | 2.94 | 0.61 | 0.7035848 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.768 | 0.32 | 1.84666 / 23.8 | element 1 |
| 2 | 6.152 | 1.28 | 1.603112 / 60.6 | element 2 |
| 3 | -36.138 | 0.05 | air |  |
| 4 | 5.155 | 0.68 | 1.638539 / 55.4 | element 3 |
| 5 | 12.283 | d5 | air |  |
| 6 | 11.941 | 0.2 | 1.834 / 37.2 | element 4 |
| 7 | 1.326 | 0.58 | air |  |
| 8 | -2.951 | 0.17 | 1.804 / 46.6 | element 5 |
| 9 | 7.313 | 0.15 | air |  |
| 10 | 2.515 | 0.59 | 1.84666 / 23.8 | element 6, asphere |
| 11 | -5.746 | 0.03 | air |  |
| 12 | -5.251 | 0.17 | 1.772499 / 49.6 | element 7 |
| 13 | 5.609 | d13 | air |  |
| 14 | infinity | 0.24 | air | stop |
| 15 | 1.988 | 0.88 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -6.724 | 0.07 | air | asphere |
| 17 | 3.021 | 0.2 | 1.805181 / 25.4 | element 9 |
| 18 | 1.756 | d18 | air |  |
| 19 | 2.963 | 0.61 | 1.51633 / 64.1 | element 10 |
| 20 | -1.935 | 0.17 | 1.805181 / 25.4 | element 11 |
| 21 | -4 | d21 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.2 | filter or cover glass, element 12 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | -1.09373 | -2.56364E-03 | 3.87936E-03 | -7.39355E-04 | -5.96622E-03 | 3.58603E-03 |
| 15 | -2.19525 | 2.43661E-02 | -3.38432E-03 | -7.29503E-04 | 1.50629E-03 | -2.62456E-04 |
| 16 | -25.3128 | 4.6836E-03 | -3.67596E-03 | 2.50751E-03 | -4.68734E-06 | -4.93152E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 6 in text.md |
| f_2 | focal length | position 2 | 6.57 | mm | 0.0263 | printed | Numerical Example 6 in text.md |
| f_3 | focal length | position 3 | 20.01 | mm | 0.08 | printed | Numerical Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficients of the third aspheric surface are printed for surface 20. They belong to surface
  16, which carries the mark in the table; rays confirm it (all light from the middle within 0.001
  instead of 0.1).
- Radius 12 is printed as "-5 251" and read as -5.251.
- The patent gives all lengths relative to the shortest focal length.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0008 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
