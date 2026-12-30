# Zoom lens, 5 elements, 30.9 to 72.82 mm, f/4.87 to 7.61

- lens: US6108146A/lens-10
- source: US6108146A
- example: Lens 10 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 30.9 to 72.82
- f_number: 4.87 to 7.61
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom assembly having an improved cam barrel".
It has 5 elements and 2 aspheric surfaces. The focal length is 30.9 to 72.82 mm at f/4.87 to 7.61.
The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are printed for the green mercury line (546.1 nm), with two to four decimals.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 30.9 | 4.87 | 2.219 | 7.494 | 8.69 |
| 2 | 38.29 | 5.46 | 4.211 | 5.502 | 13.74 |
| 3 | 47.44 | 6.09 | 5.94 | 3.773 | 19.9 |
| 4 | 58.78 | 6.81 | 7.432 | 2.281 | 27.44 |
| 5 | 72.82 | 7.61 | 8.713 | 1 | 36.68 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.957 | 3.26 | 1.606 / 43.9 | element 1 |
| 2 | -56.759 | 1 | 1.762 / 26.5 | element 2 |
| 3 | 19.858 | 4 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | -7.718 | 1 | 1.497 / 81.6 | element 3 |
| 6 | -12.647 | 0.25 | air |  |
| 7 | 25.924 | 4.474 | 1.502 / 56.28 | element 4 |
| 8 | -10.179 | d8 | air | asphere |
| 9 | -10.213 | 1.7 | 1.586 / 60.72 | element 5, asphere |
| 10 | 207.317 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 8 | -1.07394 | 5.5158E-05 | 9.3444E-06 | -6.9206E-07 | 2.4416E-08 | -4.2091E-10 | 2.7688E-12 | 0 | 0 |
| 9 | -0.23112 | 1.6177E-04 | 3.10329E-06 | -2.2765E-07 | 7.9975E-09 | -1.4109E-10 | 6.14E-13 | 1.2934E-14 | -1.2741E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.9 | mm | 0.124 | printed | Lens 10 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.69 | mm | 0.35 | printed | Lens 10 in text.md |
| f_2 | focal length | position 2 | 38.29 | mm | 0.16 | printed | Lens 10 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 13.74 | mm | 0.35 | printed | Lens 10 in text.md |
| f_3 | focal length | position 3 | 47.44 | mm | 0.24 | printed | Lens 10 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 19.9 | mm | 0.35 | printed | Lens 10 in text.md |
| f_4 | focal length | position 4 | 58.78 | mm | 0.36 | printed | Lens 10 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 27.44 | mm | 0.35 | printed | Lens 10 in text.md |
| f_5 | focal length | position 5 | 72.82 | mm | 0.55 | printed | Lens 10 in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 36.68 | mm | 0.35 | printed | Lens 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are 0.3 to 0.7 % shorter than the printed ones. The rounding of the
  printed indices to three decimals explains this: half a unit of the last digit in all five lenses
  changes the focal lengths by 0.7 to 1.4 %.
- F-numbers: calculated from the printed diameters of the stop (4.94, 5.46, 6.06, 6.71 and 7.44 mm).
  They are not printed.
- US6064533A prints the same lens.
- The terms AJ and AK (A16, A18) stand alone in their lines of the table, without telling the surface.
  They belong to surface 9: only then is the picture sharp away from the axis. At 30.9 mm and 15 mm
  from the middle, the rays through the stop then meet within 0.05 mm instead of 7 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
