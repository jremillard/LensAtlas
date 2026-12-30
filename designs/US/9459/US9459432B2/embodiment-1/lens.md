# Fisheye lens, 6 elements, 0.83 mm

- lens: US9459432B2/embodiment-1
- source: US9459432B2
- example: Embodiment 1, Tables 1 and 2, in text.md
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
- Stop: surface 8.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.89 | 0.8 | 1.49154 / 57.8 | element 1 |
| 2 | 2.489 | 2.733 | air | asphere |
| 3 | -101.246 | 0.8 | 1.53157 / 55.7 | element 2, asphere |
| 4 | 1.106 | 1.13 | air | asphere |
| 5 | 13.51 | 1.311 | 1.63552 / 24.0 | element 3, asphere |
| 6 | -3.799 | 1.178 | 1.53157 / 55.7 | element 4 |
| 7 | -2.357 | 0.05 | air | asphere |
| 8 | infinity | 0.124 | air | stop |
| 9 | 2.406 | 2.102 | 1.53157 / 55.7 | element 5, asphere |
| 10 | -0.5797 | 0.78 | 1.63552 / 24.0 | element 6, asphere |
| 11 | -1.817835 | 0.5 | air | asphere |
| 12 | infinity | 0.7 | 1.51681 / 64.1 | element 7 |
| 13 | infinity | 0.6982323 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.195114 | 0 | 0 | 0 |
| 3 | 0 | 6.72817E-04 | -3.14374E-06 | 0 |
| 4 | -0.403364 | -1.47744E-02 | -4.89579E-03 | -2.44453E-03 |
| 5 | 0 | -1.83004E-02 | -1.65022E-03 | 0 |
| 7 | -0.543911 | 1.80423E-02 | -1.6753E-02 | 0 |
| 9 | 3.61443 | 6.29084E-03 | -3.52079E-02 | 0 |
| 10 | -0.7 | -5.49329E-02 | 2.61691E-01 | 9.95043E-02 |
| 11 | -0.903479 | 3.24023E-02 | 2.4402E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| im | paraxial image distance from the last surface |  | 0.6982323 | mm | 0.0047 | printed | last thickness |
| f_element_1 | focal length of element 1 |  | -6.777 | mm | 0.020331 | printed | Table 1, column f (single lens) |
| f_element_2 | focal length of element 2 |  | -2.053 | mm | 0.006159 | printed | Table 1, column f (single lens) |
| f_element_3 | focal length of element 3 |  | 4.807 | mm | 0.014421 | printed | Table 1, column f (single lens) |
| f_element_4 | focal length of element 4 |  | 9.101 | mm | 0.027303 | printed | Table 1, column f (single lens) |
| f_element_5 | focal length of element 5 |  | 1.163 | mm | 0.003489 | printed | Table 1, column f (single lens) |
| f_element_6 | focal length of element 6 |  | -1.773 | mm | 0.005319 | printed | Table 1, column f (single lens) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length of the whole lens and no F-number. The focal length of the table
  is 0.826 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
