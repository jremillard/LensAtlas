# Folded phone camera lens, 5 elements, 12.166 mm, f/2.704

- lens: US12078868B2/example-4
- source: US12078868B2
- example: Example 4, in text.md
- type: folded phone camera lens
- elements: 5
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.166
- f_number: 2.704
- half_field_deg: 12.15
- wavelength_um: 0.5876
- reading: AI

## Description

A folded phone camera lens by Corephotonics Ltd. from the patent "Folded camera lens designs". It
has 5 elements and ten surfaces with Forbes Qcon polynomials. The focal length is 12.166 mm at f/2.704, with a half
field of 12.15 degrees. A mirror in front of it turns the light by 90 degrees, so that the lens lies
flat in the phone.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Forbes Qcon asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + u⁴ (sum of Q_m Qcon_m(u²)), with u =
  r/r_norm. Qcon_m(x) is the Jacobi polynomial P_m^(0,4)(2x - 1): Qcon_0 = 1, Qcon_1 = 6x - 5 and so
  on.

## System

- Object at infinity.
- Stop: -0.978 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.023 | 2.106 | 1.516 / 64.06 | element 1, Forbes Qcon |
| 2 | -29.206 | 0.407 | air | Forbes Qcon |
| 3 | -6.031 | 0.416 | 1.64 / 23.523 | element 2, Forbes Qcon |
| 4 | 2.646 | 0.332 | air | Forbes Qcon |
| 5 | 3.603 | 1.116 | 1.64 / 23.523 | element 3, Forbes Qcon |
| 6 | -3.735 | 0.07 | air | Forbes Qcon |
| 7 | -30.886 | 0.615 | 1.64 / 23.523 | element 4, Forbes Qcon |
| 8 | 5.462 | 0.119 | air | Forbes Qcon |
| 9 | -49.166 | 0.295 | 1.535 / 55.664 | element 5, Forbes Qcon |
| 10 | 20.515 | 5.672 | air | Forbes Qcon |
| 11 | infinity | 0.21 | 1.517 / 64.167 | plate |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.097 | 10.74 | -1.14E+00 | -3.78E-01 | -1.15E+00 | -5.05E-01 | 4.05E-02 | 2.96E-02 |
| 2 | -261.05 | 2.024 | 1.73E-01 | -2.44E-02 | 3.83E-03 | -6.77E-04 | 3.1E-04 | -3.83E-05 |
| 3 | -38.977 | 253.807 | -7.72E+04 | -6.74E+03 | -5.63E+04 | -1.1E+04 | -2.48E+03 | 7.12E+02 |
| 4 | -0.586 | 1.772 | -9.01E-02 | 4.03E-02 | -1.91E-03 | 2.21E-03 | -4.26E-04 | 1.26E-04 |
| 5 | 0.379 | 2.072 | -1.12E-01 | -1.14E-03 | -2.63E-02 | -4.36E-03 | -3.34E-03 | 3.22E-04 |
| 6 | -6.473 | 1.511 | 5.6E-02 | -2.76E-02 | 4.57E-03 | -5.15E-04 | 6.83E-06 | 2.84E-07 |
| 7 | 21.169 | 2.093 | -4.58E-01 | 9.64E-03 | 4.79E-02 | -5.53E-03 | 7.19E-03 | 2.01E-03 |
| 8 | -10.145 | 2.694 | -4.74E-01 | 1.22E-01 | -7.53E-02 | 3.93E-02 | 2.39E-02 | 3.19E-03 |
| 9 | -12510.811 | 2.547 | -2.52E-01 | -9.58E-02 | -2.01E-02 | 1.14E-02 | -6.12E-03 | 4.4E-03 |
| 10 | 104.159 | 2.013 | -2.44E-02 | -3.44E-02 | 5.39E-03 | 7.1E-03 | -1.89E-05 | 6.12E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.166 | mm | 0.049 | printed | tables 10 to 12 of text.md |
| f_element1 | focal length of element 1 in air |  | 5.426 | mm | 0.0434 | printed | tables 10 to 12 of text.md |
| f_element2 | focal length of element 2 in air |  | -2.822 | mm | 0.0226 | printed | tables 10 to 12 of text.md |
| f_element3 | focal length of element 3 in air |  | 3.047 | mm | 0.0244 | printed | tables 10 to 12 of text.md |
| f_element4 | focal length of element 4 in air |  | -7.208 | mm | 0.0577 | printed | tables 10 to 12 of text.md |
| f_element5 | focal length of element 5 in air |  | -27.026 | mm | 0.216 | printed | tables 10 to 12 of text.md |
| ttl | distance from surface 1 to the image |  | 11.856 | mm | 0.02 | printed | table 10 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Half field: calculated from half of the sensor diagonal, 2.62 mm, and the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
