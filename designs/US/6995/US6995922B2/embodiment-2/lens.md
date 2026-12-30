# Zoom lens, 9 elements, 4.0344 to 8.3533 mm, f/2.8 to 3.8306

- lens: US6995922B2/embodiment-2
- source: US6995922B2
- example: Numerical data 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.0344 to 8.3533
- f_number: 2.8 to 3.8306
- half_field_deg: 33.6 to 12.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 9 elements with 6 aspheric surfaces. The focal length is 4.0344 to 8.3533
mm at f/2.8 to 3.8306, with a half field of 33.6 to 12.9 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.03442 | 2.8 | 33.6 | 0.99719 | 6.97252 | 6.91832 | 1.21486 | 1.19324 | 1 |
| 2 | 6.48703 | 3.5064 | 21.6 | 4.01082 | 3.93783 | 4.46197 | 3.69164 | 1.19324 | 1 |
| 3 | 10.84462 | 4.3811 | 12.9 | 6.67024 | 1.30078 | 1.3029 | 6.82927 | 1.19324 | 1 |
| 4 | 5.07233 | 3.1431 | not given | 2.6429 | 5.32414 | 5.90161 | 2.2333 | 1.19324 | 1 |
| 5 | 8.35332 | 3.8306 | not given | 5.32446 | 2.62999 | 2.90629 | 5.23953 | 1.19324 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.3483 | 8.129 | 1.84666 / 23.78 | asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 9.0396 | 2.5 | 1.81474 / 37.03 | asphere |
| 4 | -32.8233 | d4 | air |  |
| 5 | -8.1045 | 0.8 | 1.7432 / 49.34 | asphere |
| 6 | 8.4127 | 0.6 | air | asphere |
| 7 | 12.7546 | 1.6 | 1.84666 / 23.78 |  |
| 8 | -106.7028 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 8.9754 | 4.0024 | 1.6935 / 53.21 | asphere |
| 11 | -15.1557 | 0.15 | air | asphere |
| 12 | 7.5875 | 2.1316 | 1.56384 / 60.67 |  |
| 13 | -20.3311 | 0.7 | 1.84666 / 23.78 |  |
| 14 | 4.9874 | d14 | air |  |
| 15 | 11.2264 | 1.8 | 1.48749 / 70.23 |  |
| 16 | -65.9576 | d16 | air |  |
| 17 | 9.5328 | 1.6 | 1.68893 / 31.07 |  |
| 18 | 21.6839 | 0.7 | air |  |
| 19 | infinity | 1.4 | 1.51633 / 64.14 | filter or cover glass |
| 20 | infinity | 0.6 | air |  |
| 21 | infinity | 0.6 | 1.51633 / 64.14 | filter or cover glass |
| 22 | infinity | d22 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 1.3617E-03 | -1.7282E-05 | 2.6915E-07 | 0 |
| 3 | 0 | 0 | -6.1114E-04 | 3.0939E-06 | -2.4794E-08 | 0 |
| 5 | 0 | 0 | 1.6829E-03 | -2.0954E-05 | -1.3539E-07 | 0 |
| 6 | 0 | 0 | 9.035E-04 | 2.7458E-05 | -2.1856E-06 | 0 |
| 10 | 0 | 0 | -3.2035E-04 | -3.346E-06 | -2.5697E-07 | 0 |
| 11 | 0 | 0 | -2.0533E-05 | -5.3567E-06 | -1.4764E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.03442 | mm | 0.0161 | printed | zoom data of numerical data 2 in text.md |
| f_2 | focal length | position 2 | 6.48703 | mm | 0.0259 | printed | zoom data of numerical data 2 in text.md |
| f_3 | focal length | position 3 | 10.84462 | mm | 0.0434 | printed | zoom data of numerical data 2 in text.md |
| f_4 | focal length | position 4 | 5.07233 | mm | 0.0203 | printed | zoom data of numerical data 2 in text.md |
| f_5 | focal length | position 5 | 8.35332 | mm | 0.0334 | printed | zoom data of numerical data 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the two faces of a prism that reflects the light once inside; the table
  unfolds the path.
- The half fields are those of tables 1 to 4 of the patent. At the widest position the outermost
  rays do not all pass with the full opening; the patent gives no edge radii.
- The back distance D22 is printed as 1.0; the calculated focus is given here, as in embodiment 1,
  which prints 1.0 as well.
- A8 of surface 3 is printed "-2.4794 x 10^8", which has lost the minus sign of the exponent. Radius
  20 is printed as 0 and is the flat face of the filter.
- The table was read by an AI from the text of the patent and traced before it was taken.
