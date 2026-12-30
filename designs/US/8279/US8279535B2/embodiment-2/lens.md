# Wafer-level camera lens, 6 layers

- lens: US8279535B2/embodiment-2
- source: US8279535B2
- example: Second embodiment, tables II-1 and II-2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by OmniVision from the patent "Image capture lens modules and image capture
systems". It is made of two glass plates with resin lenses on both sides, produced as whole wafers.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.865061498 | 0.243921129 | 1.472 / 59 | element 1, asphere |
| 2 | infinity | 0.7 | 1.516 / 62.6 | element 2 |
| 3 | infinity | 0.110772828 | 1.596 / 29.5 | element 3, asphere |
| 4 | 4.237668711 | 0.298735586 | air |  |
| 5 | -2.223361317 | 0.15 | 1.596 / 29.5 | element 4, asphere |
| 6 | infinity | 0.8 | 1.516 / 62.6 | element 5 |
| 7 | infinity | 0.38502141 | 1.596 / 29.5 | element 6, asphere |
| 8 | 11.70118589 | 0.15 | air |  |
| 9 | infinity | 0.3 | 1.52 / 60 | cover glass |
| 10 | infinity | 0.282353304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.760089 | 1.21872E-01 | 7.3816E-02 | 1.16174E-01 | 1.40321E-01 | 0 | 0 |
| 3 | 52.16469 | -4.9867E-02 | 1.93086E-01 | -4.02285E-01 | 1.95662E-01 | 0 | 0 |
| 5 | 0 | -5.36059E-01 | 2.46046E-01 | -3.222015E+00 | -7.360828E+00 | 6.49565E+01 | -1.50003E+02 |
| 7 | 0 | -6.5606E-02 | -4.8009E-02 | 5.9765E-02 | -4.7822E-02 | 1.7815E-02 | -2.672E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.282353304 | mm | 0.02 | printed | table II-1 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length. The table gives 3.136 mm.
- The Abbe number of the second resin is printed as 295, without its decimal point. It is 29.5.
- In the aspheric table the column K holds the radius again. The next columns are read as K, A4, A6
  and so on to A14. With that reading the lens is sharp.
- The conic constant of surface 1 is printed as 0.760089. With it the blur on the axis is 0.06 mm
  RMS, with -0.760089 it is 0.001 mm. The other two examples have a negative one too. So -0.760089
  is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
