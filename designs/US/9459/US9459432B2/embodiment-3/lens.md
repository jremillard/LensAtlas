# Fisheye lens, 6 elements, 0.83 mm

- lens: US9459432B2/embodiment-3
- source: US9459432B2
- example: Embodiment 3, Tables 5 and 6, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens by Nidec Sankyo with six lenses, mostly of plastic, for a view of 190 degrees. The
last two lenses are cemented and aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.26 | 0.8 | 1.49154 / 57.8 | element 1 |
| 2 | 2.502 | 2.723 | air | asphere |
| 3 | -128.636 | 0.8 | 1.53157 / 55.7 | element 2, asphere |
| 4 | 1.109 | 1.1 | air | asphere |
| 5 | 14.48 | 1.307 | 1.63552 / 24.0 | element 3, asphere |
| 6 | -3.825 | 0.05 | air |  |
| 7 | -3.912 | 1.169 | 1.53157 / 55.7 | element 4 |
| 8 | -2.334 | 0.05 | air | asphere |
| 9 | infinity | 0.118 | air | stop |
| 10 | 2.41 | 2.113 | 1.53157 / 55.7 | element 5, asphere |
| 11 | -0.5801 | 0.78 | 1.63552 / 24.0 | element 6, asphere |
| 12 | -1.805916 | 0.5 | air | asphere |
| 13 | infinity | 0.7 | 1.51681 / 64.1 | element 7 |
| 14 | infinity | 0.6790457 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.186896 | 0 | 0 | 0 |
| 3 | 0 | 6.89166E-04 | -1.23913E-06 | 0 |
| 4 | -0.405556 | -1.55722E-02 | -5.05802E-03 | -2.66756E-03 |
| 5 | 0 | -1.85063E-02 | -1.64498E-03 | 0 |
| 8 | -0.534967 | 1.79393E-02 | -1.70343E-02 | 0 |
| 10 | 3.62868 | 5.81555E-03 | -3.45873E-02 | 0 |
| 11 | -0.7 | -5.51729E-02 | 2.63486E-01 | 1.00069E-01 |
| 12 | -0.920311 | 3.27133E-02 | 2.4567E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| im | paraxial image distance from the last surface |  | 0.6790457 | mm | 0.0046 | printed | last thickness |
| f_element_1 | focal length of element 1 |  | -6.747 | mm | 0.020241 | printed | Table 5, column f (single lens) |
| f_element_2 | focal length of element 2 |  | -2.064 | mm | 0.006192 | printed | Table 5, column f (single lens) |
| f_element_3 | focal length of element 3 |  | 4.897 | mm | 0.014691 | printed | Table 5, column f (single lens) |
| f_element_4 | focal length of element 4 |  | 8.659 | mm | 0.025977 | printed | Table 5, column f (single lens) |
| f_element_5 | focal length of element 5 |  | 1.165 | mm | 0.003495 | printed | Table 5, column f (single lens) |
| f_element_6 | focal length of element 6 |  | -1.786 | mm | 0.005358 | printed | Table 5, column f (single lens) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length of the whole lens and no F-number. The focal length of the table
  is 0.826 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
