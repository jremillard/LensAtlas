# Zoom lens, 10 elements, 15.3 to 45 mm, f/4.12

- lens: US12724245B2/example-2
- source: US12724245B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 15.3 to 45
- f_number: 4.12
- half_field_deg: 41.68 to 16.51
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon from a patent on lenses with thin resin layers. It has 10 elements and 3
aspheric surfaces. The focal length is 15.3 to 45 mm at f/4.12, with a half field of 41.68 to 16.51
degrees.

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

| position | focal length | F-number | half field (deg) | object distance | d7 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 15.3 | 4.12 | 41.68 | infinity | 24.7972 | 1.5 | 6.0712 |
| 2 | 30 | 4.12 | 24.91 | infinity | 8.869 | 5.6039 | 17.8923 |
| 3 | 45 | 4.12 | 16.51 | infinity | 1 | 12.7178 | 18.601 |
| 4 | not given | not given | not given | 215.0042 | 24.7972 | 2.1066 | 5.4947 |
| 5 | not given | not given | not given | 215.004 | 8.869 | 7.2481 | 16.3474 |
| 6 | not given | not given | not given | 215.0175 | 1 | 16.541 | 14.9773 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.7026 | 1.2 | 1.62041 / 60.29 | element 1 |
| 2 | 13.4105 | 8 | air |  |
| 3 | -39.5335 | 0.1 | 1.58212 / 31.72 | resin, asphere |
| 4 | -39.9499 | 1 | 1.6779 / 55.35 | element 2 |
| 5 | 55.5002 | 0.465 | air |  |
| 6 | 29.4638 | 2.35 | 1.84666 / 23.78 | element 3 |
| 7 | 82.0347 | d7 | air |  |
| 8 | 25.2835 | 0.1 | 1.57844 / 32.31 | resin, asphere |
| 9 | 26.234 | 2.8 | 1.6968 / 55.53 | element 4 |
| 10 | -185.6544 | 0.3 | air |  |
| 11 | 20.2547 | 3.9 | 1.497 / 81.54 | element 5 |
| 12 | -31.0915 | 0.6 | 1.64769 / 33.79 | element 6 |
| 13 | -115.4026 | 1.5 | air |  |
| 14 | infinity | 1.5 | air |  |
| 15 | 50.0711 | 0.6 | 1.77047 / 29.74 | element 7 |
| 16 | 12.8607 | 1.6 | air |  |
| 17 | 21.4799 | 2.75 | 1.6968 / 55.53 | element 8 |
| 18 | -49.727 | d18 | air |  |
| 19 | -235.5077 | 0.1 | 1.58946 / 30.62 | resin, asphere |
| 20 | -195.1432 | 0.6 | 1.62041 / 60.29 | element 9 |
| 21 | 18.6696 | d21 | air |  |
| 22 | 683.9337 | 4 | 1.62299 / 58.16 | element 10 |
| 23 | -29.0368 | 17.6666 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.72175E-06 | -3.62012E-08 | 2.89635E-10 | -1.85987E-12 | 4.91437E-15 |
| 8 | 0 | -2.21536E-05 | 7.40283E-08 | -9.30185E-10 | 4.69479E-12 | 0 |
| 19 | 0 | -2.22656E-05 | 8.28531E-08 | 7.05625E-09 | -9.52391E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.3 | mm | 0.0612 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 45 | mm | 0.18 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space d7 is missing in the list of variable spaces. The lens table has 24.7972 mm for the
  short end. The others are calculated: 8.869 mm and 1 mm give the printed focal lengths, the
  printed back focus and, within 0.05 mm, the printed overall length. The same values serve for the
  near settings.
- Positions 4 to 6 are the settings for a near object at the three zoom positions. Their focal
  lengths are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
