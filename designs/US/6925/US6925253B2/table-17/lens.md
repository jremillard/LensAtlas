# Zoom lens for a digital still camera, 5.1-15.3 mm, f/2.75-4.77, table 17

- lens: US6925253B2/table-17
- source: US6925253B2
- example: Table 17 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 15.3
- f_number: 2.75 to 4.77
- half_field_deg: 32.84 to 11.84
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and electronic
still camera using it". It has 9 elements and 3 aspheric surfaces. The focal length is 5.1 to 15.3
mm at f/2.75 to 4.77, with a half field of 32.84 to 11.84 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.75 | 32.84 | 19.218 | 2.763 | 1.99 | 1.870226 |
| 2 | 8.834 | 3.46 | 20.08 | 8.221 | 7.191 | 1.99 | 1.871522 |
| 3 | 15.3 | 4.77 | 11.84 | 1.873 | 14.86 | 1.99 | 1.873931 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.549 | 1.03 | 1.7725 / 49.6 | element 1 |
| 2 | 5.881 | 2.178 | air |  |
| 3 | 37.79 | 1.04 | 1.60602 / 57.8 | element 2 |
| 4 | 9.029 | 2.278 | air | asphere |
| 5 | 13.155 | 1.92 | 1.74077 / 27.8 | element 3 |
| 6 | 54.94 | d6 | air |  |
| 7 | infinity | 0.896 | air | stop |
| 8 | 6.805 | 2.17 | 1.60602 / 57.8 | element 4, asphere |
| 9 | infinity | 0.962 | air |  |
| 10 | 11.672 | 1.92 | 1.6968 / 55.5 | element 5 |
| 11 | 159.321 | 0.89 | 1.80518 / 25.5 | element 6 |
| 12 | 5.773 | 0.677 | air |  |
| 13 | 15.441 | 2 | 1.60602 / 57.8 | element 7, asphere |
| 14 | -157.952 | d14 | air |  |
| 15 | 33.561 | 1.53 | 1.5168 / 64.2 | element 8 |
| 16 | -33.561 | d16 | air |  |
| 17 | infinity | 3.37 | 1.5168 / 64.2 | element 9 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.390916 | -3.33119E-04 | -7.91113E-06 | 2.10942E-07 | -1.05499E-08 |
| 8 | -0.0946819 | -1.82568E-04 | -1.25225E-06 | -3.68305E-08 | -1.18383E-09 |
| 13 | 0 | -5.99418E-04 | -2.53415E-05 | -1.58225E-07 | -1.36821E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.0204 | printed | Table 17 in text.md |
| f_2 | focal length | position 2 | 8.834 | mm | 0.0353 | printed | Table 17 in text.md |
| f_3 | focal length | position 3 | 15.3 | mm | 0.0612 | printed | Table 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last block is the filter and cover glass. The patent does not print the distance from there to
  the sensor.
- Misprint corrected: `G` (A10) of surface 4 is printed as -1.05499e-10. The other embodiments have
  -0.6e-8 to -1.7e-8 there. With -1.05499e-8 the spot of light at the edge of the field is 31
  instead of 207 micrometers wide at the short end.
- The table was read by an AI from the text of the patent and traced before it was taken.
