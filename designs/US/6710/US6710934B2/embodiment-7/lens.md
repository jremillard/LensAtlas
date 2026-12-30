# Zoom lens, 7 elements, 8.21 to 23.63 mm, f/2.81 to 4.98

- lens: US6710934B2/embodiment-7
- source: US6710934B2
- example: Seventh embodiment in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.21 to 23.63
- f_number: 2.81 to 4.98
- half_field_deg: 29.51 to 10.71
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements and 3 aspheric surfaces. The focal length is 8.21 to 23.63 mm at f/2.81 to 4.98, with a
half field of 29.51 to 10.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 8.21 | 2.81 | 29.51 | 20.081 | 8.267 | 2.941 | 1.410277 |
| 2 | 15.76 | 3.88 | 15.92 | 7.262 | 17.103 | 2.31 | 1.410956 |
| 3 | 23.63 | 4.98 | 10.71 | 2.46 | 25.583 | 2.003 | 1.414149 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.2 | 1.5 | 1.8043 / 40.9 | element 1 |
| 2 | 7.015 | 2.37 | air | asphere |
| 3 | 12.76 | 2.35 | 1.847 / 23.8 | element 2 |
| 4 | 45.132 | d4 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | 10.455 | 3.4 | 1.5145 / 63.1 | element 3, asphere |
| 7 | -19.21 | 0.44 | air |  |
| 8 | 13.5 | 2.4 | 1.835 / 43 | element 4 |
| 9 | -7.18 | 0.6 | 1.6727 / 32.2 | element 5 |
| 10 | 5.53 | d10 | air |  |
| 11 | 20.04 | 2.55 | 1.5145 / 63.1 | element 6 |
| 12 | -54.5 | d12 | air | asphere |
| 13 | infinity | 3 | 1.5168 / 64.2 | element 7 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.600402 | -4.19472E-05 | 2.69824E-07 | -2.16852E-08 | 1.36418E-10 |
| 6 | -3.536689 | -3.34452E-05 | -5.55785E-06 | -1.43368E-07 | 2.31754E-09 |
| 12 | 84.603002 | 9.73303E-05 | -1.70802E-06 | 5.1434E-08 | 1.32618E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.21 | mm | 0.0328 | printed | Seventh embodiment in text.md |
| f_2 | focal length | position 2 | 15.76 | mm | 0.063 | printed | Seventh embodiment in text.md |
| f_3 | focal length | position 3 | 23.63 | mm | 0.0945 | printed | Seventh embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lost minus sign: A8 of surface 6 is printed as 0.143368E-06. With it the light misses the focus by
  up to 3 mm at full aperture; with -0.143368E-06 it stays within a few hundredths, as in the sister
  embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
