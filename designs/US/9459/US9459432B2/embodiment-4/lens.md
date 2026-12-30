# Fisheye lens, 6 elements, 0.80 mm

- lens: US9459432B2/embodiment-4
- source: US9459432B2
- example: Embodiment 4, Tables 7 and 8, in text.md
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
| 1 | 14.15 | 0.8 | 1.53157 / 55.7 | element 1 |
| 2 | 3.477 | 2.014 | air | asphere |
| 3 | 19.78 | 0.8 | 1.53157 / 55.7 | element 2, asphere |
| 4 | 1.211 | 1.755 | air | asphere |
| 5 | -20.14 | 0.8 | 1.53157 / 55.7 | element 3, asphere |
| 6 | 2.299 | 0.05 | air |  |
| 7 | 2.286 | 2.058 | 1.58305 / 30.2 | element 4 |
| 8 | -2.081 | 0 | air | asphere |
| 9 | infinity | 0.369 | air | stop |
| 10 | 3.119 | 0.8 | 1.63281 / 23.4 | element 5, asphere |
| 11 | 0.6216 | 2.514 | 1.53157 / 55.7 | element 6, asphere |
| 12 | -1.574894 | 0.5 | air | asphere |
| 13 | infinity | 0.7 | 1.51680 / 64.2 | element 7 |
| 14 | infinity | 0.5443644 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.00344583 | 0 | 0 | 0 | 0 |
| 3 | 0 | 2.08068E-03 | -4.48001E-06 | 0 | 0 |
| 4 | -0.414757 | -1.65342E-02 | -6.26372E-03 | 1.83357E-03 | 0 |
| 5 | 0 | -1.67839E-02 | 3.14183E-03 | -2.71642E-03 | 0 |
| 8 | -2.25649 | -1.42201E-03 | -3.52874E-03 | 0 | 0 |
| 10 | -5.58428 | 7.86988E-03 | -5.17717E-04 | 1.91385E-03 | 0 |
| 11 | -1.09803 | -3.5903E-02 | -5.41933E-02 | 9.71427E-02 | -3.70541E-02 |
| 12 | -2.38307 | -8.446E-05 | 1.77223E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| im | paraxial image distance from the last surface |  | 0.5443644 | mm | 0.00218 | printed | last thickness |
| f_element_1 | focal length of element 1 |  | -8.903 | mm | 0.026709 | printed | Table 7, column f (single lens) |
| f_element_2 | focal length of element 2 |  | -2.464 | mm | 0.007392 | printed | Table 7, column f (single lens) |
| f_element_3 | focal length of element 3 |  | -3.834 | mm | 0.011502 | printed | Table 7, column f (single lens) |
| f_element_4 | focal length of element 4 |  | 2.261 | mm | 0.006783 | printed | Table 7, column f (single lens) |
| f_element_5 | focal length of element 5 |  | -1.401 | mm | 0.004203 | printed | Table 7, column f (single lens) |
| f_element_6 | focal length of element 6 |  | 1.391 | mm | 0.004173 | printed | Table 7, column f (single lens) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length of the whole lens and no F-number. The focal length of the table
  is 0.800 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
