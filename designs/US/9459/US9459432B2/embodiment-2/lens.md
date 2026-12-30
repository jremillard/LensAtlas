# Fisheye lens, 6 elements, 0.82 mm

- lens: US9459432B2/embodiment-2
- source: US9459432B2
- example: Embodiment 2, Tables 3 and 4, in text.md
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
| 1 | 12.88 | 0.8 | 1.49154 / 57.8 | element 1 |
| 2 | 3.533 | 2.106 | air | asphere |
| 3 | 29.34 | 0.8 | 1.53157 / 55.7 | element 2, asphere |
| 4 | 1.133 | 1.319 | air | asphere |
| 5 | -31.53 | 0.74 | 1.53157 / 55.7 | element 3, asphere |
| 6 | 17.46 | 2.248 | 1.63551 / 24.0 | element 4 |
| 7 | -2.439 | 0 | air | asphere |
| 8 | infinity | 0.509 | air | stop |
| 9 | 2.471 | 0.8 | 1.63551 / 24.0 | element 5, asphere |
| 10 | 0.6165 | 2.708 | 1.53157 / 55.7 | element 6, asphere |
| 11 | -1.415502 | 0.5 | air | asphere |
| 12 | infinity | 0.7 | 1.51680 / 64.2 | element 7 |
| 13 | infinity | 0.4554926 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.139152 | 0 | 0 | 0 |
| 3 | 0 | 2.01151E-03 | 1.87577E-05 | 0 |
| 4 | -0.353482 | -2.08801E-02 | -6.32936E-03 | 3.20122E-03 |
| 5 | 0 | -1.23706E-02 | 2.98015E-03 | -3.77033E-03 |
| 7 | -1.25099 | -1.14416E-02 | -7.48154E-03 | 1.47605E-02 |
| 9 | -5.42222 | 5.96913E-03 | -7.77122E-03 | 8.49129E-03 |
| 10 | -1.04164 | -1.52942E-02 | -3.44434E-02 | 2.46943E-02 |
| 11 | -2.41518 | -6.87225E-03 | -3.32381E-04 | 4.53425E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| im | paraxial image distance from the last surface |  | 0.4554926 | mm | 0.00182 | printed | last thickness |
| f_element_1 | focal length of element 1 |  | -10.192 | mm | 0.030576 | printed | Table 3, column f (single lens) |
| f_element_2 | focal length of element 2 |  | -2.239 | mm | 0.006717 | printed | Table 3, column f (single lens) |
| f_element_3 | focal length of element 3 |  | -21.029 | mm | 0.063087 | printed | Table 3, column f (single lens) |
| f_element_4 | focal length of element 4 |  | 3.522 | mm | 0.010566 | printed | Table 3, column f (single lens) |
| f_element_5 | focal length of element 5 |  | -1.553 | mm | 0.004659 | printed | Table 3, column f (single lens) |
| f_element_6 | focal length of element 6 |  | 1.503 | mm | 0.004509 | printed | Table 3, column f (single lens) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length of the whole lens and no F-number. The focal length of the table
  is 0.820 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
