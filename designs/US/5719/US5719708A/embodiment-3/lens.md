# Zoom lens, 13 elements, 9.064 to 53.524 mm, f/2

- lens: US5719708A/embodiment-3
- source: US5719708A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.064 to 53.524
- f_number: 2
- half_field_deg: 25.19 to 4.14
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements and
2 aspheric surfaces. The focal length is 9.064 to 53.524 mm at f/2, with a half field of 25.19 to
4.14 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 9.064 | 2 | 25.19 | 1.5 | 26.6714 | 8.3126 | 12.13448 |
| 2 | 22.381 | not given | 10.01 | 15.6062 | 12.5812 | 6.1842 | 14.25367 |
| 3 | 53.524 | 2 | 4.14 | 26.2099 | 2.0017 | 9.0885 | 11.32941 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.585 | 1.8 | 1.84281 / 21 | element 1 |
| 2 | 38.3498 | 5.3 | 1.6052 / 65.48 | element 2 |
| 3 | -281.742 | 0.1 | air |  |
| 4 | 32.2623 | 3.8008 | 1.49845 / 81.61 | element 3 |
| 5 | 81.4762 | d5 | air |  |
| 6 | -2087.8956 | 1 | 1.62032 / 63.39 | element 4 |
| 7 | 11.3242 | 4.4098 | air |  |
| 8 | -18.7185 | 1 | 1.62032 / 63.39 | element 5 |
| 9 | 50.6768 | 0.2 | air |  |
| 10 | 26.2139 | 2.4112 | 1.84281 / 21 | element 6 |
| 11 | 111.5478 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 21.8683 | 2 | 1.64254 / 60.09 | element 7, asphere |
| 14 | 55.1948 | 0.1 | air |  |
| 15 | 12.506 | 2.8104 | 1.64254 / 60.09 | element 8 |
| 16 | -175.4794 | 0.9 | 1.63004 / 35.7 | element 9 |
| 17 | 13.9236 | d17 | air |  |
| 18 | 24.9577 | 3 | 1.69979 / 55.53 | element 10, asphere |
| 19 | -18.4983 | 0.8039 | 1.67158 / 33.04 | element 11 |
| 20 | 67.7348 | 0.1 | air |  |
| 21 | 17.8726 | 2.2093 | 1.65425 / 58.52 | element 12 |
| 22 | -35.6769 | 0.1 | air |  |
| 23 | 21.0041 | 1.62 | 1.63004 / 35.7 | element 13 |
| 24 | 9.6502 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -2.9067E-05 | -7.8629E-08 | -3.4758E-10 |
| 18 | 0 | -1.0508E-04 | -2.5859E-07 | -2.6124E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.064 | mm | 0.0363 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 22.381 | mm | 0.0895 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 53.524 | mm | 0.214 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the radius of surface 13 as "21,8683". Taken as 21.8683.
- Misprint corrected: the index of the lens between surfaces 15 and 16 is 1.64254, the patent text
  has 1.65254. The Abbe number 60.09 belongs to 1.64254, the glass of the lens before it.
- The text leaves out the space behind surface 22. Taken as 0.1, like the space behind surface 20:
  with it and the index above all three printed focal lengths follow within 0.01 %.
- The text prints the last aspheric term of surface 13 as -0.34758E+9. Taken as -0.34758E-9.
- The table was read by an AI from the text of the patent and traced before it was taken.
