# Wafer-level camera lens, 6 layers

- lens: US8279535B2/embodiment-3
- source: US8279535B2
- example: Third embodiment, tables III-1 and III-2, in text.md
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
| 1 | 0.90564182 | 0.28 | 1.511 / 57 | element 1, asphere |
| 2 | infinity | 0.7 | 1.516 / 62.6 | element 2 |
| 3 | infinity | 0.025 | 1.596 / 29.5 | element 3, asphere |
| 4 | 2.918080373 | 0.325862511 | air |  |
| 5 | -3.621744275 | 0.025 | 1.596 / 29.5 | element 4, asphere |
| 6 | infinity | 0.8 | 1.516 / 62.6 | element 5 |
| 7 | infinity | 0.385 | 1.596 / 29.5 | element 6, asphere |
| 8 | 4.937975298 | 0.25 | air |  |
| 9 | infinity | 0.5 | 1.52 / 60 | cover glass |
| 10 | infinity | 0.038957922 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.7573 | 1.095E-01 | 5.097E-02 | 2.5945E-01 | -2.1829E-01 | 0 | 0 |
| 3 | -21.005 | 6.048E-02 | 1.25031E+00 | -4.4746E+00 | 9.34938E+00 | 0 | 0 |
| 5 | 0 | -6.4324E-01 | 9.398E-01 | -3.83695E+00 | -7.29161E+00 | 5.500058E+01 | -1.0379062E+02 |
| 7 | 0 | -1.6396E-01 | 1.0583E-01 | -1.122E-01 | 5.372E-02 | -1.406E-02 | 1.39E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.038957922 | mm | 0.02 | printed | table III-1 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length. The table gives 3.011 mm.
- The Abbe number of the second resin is printed as 295, without its decimal point. It is 29.5.
- In the aspheric table the column K holds the radius again. The next columns are read as K, A4, A6
  and so on to A14. With that reading the lens is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
