# Wide zoom lens for a digital camera, 4.33-10.3 mm, f/2.40, embodiment 2

- lens: US6839183B2/embodiment-2
- source: US6839183B2
- example: Embodiment 2, table 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 10.29
- f_number: 2.4 to 2.8
- half_field_deg: 40.22 to 19
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and portable information
terminal device". It has 8 elements and 4 aspheric surfaces. The focal length is 4.33 to 10.29 mm at
f/2.4 to 2.8, with a half field of 40.22 to 19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.33 | 2.4 | 40.22 | 12.96 | 1.45 | 2.944 | 1.00137 |
| 2 | 6.64 | not given | not given | 6.02 | 4.54 | 2.775 | 1.001667 |
| 3 | 10.29 | 2.8 | 19 | 1.36 | 9.14 | 2.663 | 1.005239 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.113 | 2.11 | 1.7725 / 49.62 | element 1 |
| 2 | 6.771 | 1.28 | air |  |
| 3 | 12.954 | 1.01 | 1.7433 / 49.33 | element 2 |
| 4 | 4.812 | 1.29 | air | asphere |
| 5 | 8.371 | 2.28 | 1.72825 / 28.32 | element 3 |
| 6 | 76.3543 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 5.183 | 2.71 | 1.73077 / 40.5 | element 4, asphere |
| 9 | -26.026 | 0.33 | air |  |
| 10 | -15.984 | 0.8 | 1.80518 / 25.46 | element 5 |
| 11 | 4.855 | 0.4 | air |  |
| 12 | 7.141 | 2.69 | 1.56384 / 60.83 | element 6 |
| 13 | -10.77 | d13 | air | asphere |
| 14 | 13.431 | 1.67 | 1.48749 / 70.44 | element 7, asphere |
| 15 | 163.76 | d15 | air |  |
| 16 | infinity | 3.25 | 1.5168 / 64.2 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A8 | A10 | A12 | A14 | A15 | A18 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -9.85208E-04 | 0 | -5.68757E-05 | 3.93763E-06 | -2.94448E-07 | -5.86638E-09 | 1.1344E-09 | -3.404E-11 | -3.48568E-14 |
| 8 | 0 | -2.80888E-04 | 0 | -1.4668E-05 | 9.27344E-07 | -4.72264E-08 | 0 | 0 | 0 | 0 |
| 13 | 0 | 5.55782E-04 | 4.65359E-05 | 0 | -4.36558E-06 | 3.66469E-07 | 0 | 0 | 0 | 0 |
| 14 | 0 | -2.28823E-04 | 0 | 2.70113E-05 | -2.14113E-06 | 7.50132E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | Embodiment 2, table 3 in text.md |
| f_2 | focal length | position 2 | 6.64 | mm | 0.0266 | printed | Embodiment 2, table 3 in text.md |
| f_3 | focal length | position 3 | 10.29 | mm | 0.0412 | printed | Embodiment 2, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 6 is printed as 763.543 and was read as 76.3543. Then the three focal
  lengths follow to 0.1 %, and the image lies 1.00 mm behind the filter, as in the other examples.
- The patent does not print the distance from the filter to the image. It comes out as 1.00 mm at
  all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
