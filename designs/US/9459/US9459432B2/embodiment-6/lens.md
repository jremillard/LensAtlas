# Wide-angle lens, 6 elements, 1.41 mm

- lens: US9459432B2/embodiment-6
- source: US9459432B2
- example: Embodiment 6, Tables 11 and 12, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens by Nidec Sankyo with six lenses, mostly of plastic, for a view of 130 degrees. The
last two lenses are cemented and aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.982 | 0.8 | 1.49154 / 57.8 | element 1 |
| 2 | 1.76 | 2.22 | air | asphere |
| 3 | -42.342 | 0.7 | 1.53157 / 55.7 | element 2, asphere |
| 4 | 2.277 | 1.216 | air | asphere |
| 5 | 5.439 | 0.82 | 1.63551 / 24.0 | element 3, asphere |
| 6 | 11.313 | 1.178 | 1.53157 / 55.7 | element 4 |
| 7 | -3.096 | 0.1 | air | asphere |
| 8 | infinity | 0.146 | air | stop |
| 9 | 2.661 | 2.725 | 1.53157 / 55.7 | element 5, asphere |
| 10 | -1 | 0.7 | 1.63551 / 24.0 | element 6, asphere |
| 11 | -5.138663 | 0.5 | air | asphere |
| 12 | infinity | 0.7 | 1.51680 / 64.2 | element 7 |
| 13 | infinity | 1.126517 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.4 | 0 | 0 |
| 3 | 0 | 2.93494E-04 | 1.96878E-04 |
| 4 | 0.773054 | 1.03623E-03 | -2.1448E-03 |
| 5 | 0 | -8.94462E-03 | -2.20493E-03 |
| 7 | 1.28696 | -4.94042E-03 | 1.6998E-03 |
| 9 | -1.05753 | 3.11226E-03 | 3.33974E-03 |
| 10 | -0.52 | -1.15988E-02 | 5.10173E-02 |
| 11 | -5 | 1.88888E-02 | 1.02096E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| im | paraxial image distance from the last surface |  | 1.126517 | mm | 0.00451 | printed | last thickness |
| f_element_1 | focal length of element 1 |  | -3.926 | mm | 0.011778 | printed | Table 11, column f (single lens) |
| f_element_2 | focal length of element 2 |  | -4.043 | mm | 0.012129 | printed | Table 11, column f (single lens) |
| f_element_3 | focal length of element 3 |  | 15.635 | mm | 0.046905 | printed | Table 11, column f (single lens) |
| f_element_4 | focal length of element 4 |  | 4.706 | mm | 0.014118 | printed | Table 11, column f (single lens) |
| f_element_5 | focal length of element 5 |  | 1.844 | mm | 0.005532 | printed | Table 11, column f (single lens) |
| f_element_6 | focal length of element 6 |  | -2.091 | mm | 0.006273 | printed | Table 11, column f (single lens) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length of the whole lens and no F-number. The focal length of the table
  is 1.410 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
