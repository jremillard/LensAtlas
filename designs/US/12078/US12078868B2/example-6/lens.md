# Folded phone camera lens, 5 elements, 15 mm, f/2.727

- lens: US12078868B2/example-6
- source: US12078868B2
- example: Example 6, in text.md
- type: folded phone camera lens
- elements: 5
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15
- f_number: 2.727
- half_field_deg: 11.05
- wavelength_um: 0.5876
- reading: AI

## Description

A folded phone camera lens by Corephotonics Ltd. from the patent "Folded camera lens designs". It
has 5 elements and ten surfaces with Forbes Qcon polynomials. The focal length is 15 mm at f/2.727, with a half field of
11.05 degrees. A mirror in front of it turns the light by 90 degrees, so that the lens lies flat in
the phone.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Forbes Qcon asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + u⁴ (sum of Q_m Qcon_m(u²)), with u =
  r/r_norm. Qcon_m(x) is the Jacobi polynomial P_m^(0,4)(2x - 1): Qcon_0 = 1, Qcon_1 = 6x - 5 and so
  on.

## System

- Object at infinity.
- Stop: -1.203 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.75 | 2.162 | 1.535 / 55.664 | element 1, Forbes Qcon |
| 2 | -22.438 | 0.539 | air | Forbes Qcon |
| 3 | -17.108 | 0.457 | 1.64 / 23.523 | element 2, Forbes Qcon |
| 4 | 3.324 | 1.262 | air | Forbes Qcon |
| 5 | 6.131 | 1.245 | 1.64 / 23.523 | element 3, Forbes Qcon |
| 6 | -5.162 | 0.187 | air | Forbes Qcon |
| 7 | -20.03 | 0.751 | 1.64 / 23.523 | element 4, Forbes Qcon |
| 8 | 5.975 | 0.73 | air | Forbes Qcon |
| 9 | -101.515 | 0.424 | 1.535 / 55.664 | element 5, Forbes Qcon |
| 10 | 34.419 | 6.04 | air | Forbes Qcon |
| 11 | infinity | 0.21 | 1.517 / 64.167 | plate |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.164 | 3.223 | 2.5E-01 | 8.12E-02 | 2.71E-02 | 7.56E-03 | 1.6E-03 | 2.07E-04 |
| 2 | 53.332 | 2.702 | 2.22E-01 | -9.6E-03 | 2.41E-03 | -1.18E-03 | 2.91E-05 | -6.96E-05 |
| 3 | 45.903 | 2.268 | -5.44E-03 | 1.88E-02 | -2.59E-03 | 1.22E-03 | -7.59E-05 | 8.13E-05 |
| 4 | 0.186 | 1.948 | -1.15E-01 | 1.98E-02 | -2.5E-03 | 7.16E-04 | -7.79E-05 | 1.74E-05 |
| 5 | 0.869 | 2.132 | -7.4E-02 | 2.05E-03 | 5.01E-04 | 9.64E-04 | 5.64E-05 | -2.93E-05 |
| 6 | -1.245 | 2.101 | 1.29E-02 | -1.11E-02 | 3.57E-03 | 1.04E-04 | -5.7E-05 | 2.15E-05 |
| 7 | -61.046 | 2.042 | 1.91E-03 | -7.33E-03 | 4.02E-03 | -1.04E-03 | -1.78E-04 | 4.51E-05 |
| 8 | 2.955 | 2.2 | -4.49E-02 | 3.68E-03 | -1.9E-03 | -1.26E-03 | 7.28E-04 | 2.56E-04 |
| 9 | 1130.31 | 2.18 | -3.03E-01 | 5.71E-03 | -7.06E-03 | -5.26E-04 | 6.41E-04 | 1.72E-04 |
| 10 | -793.748 | 2.244 | -3.17E-01 | -1.03E-03 | -5.39E-03 | -1.63E-05 | 3.23E-04 | 2.47E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15 | mm | 0.06 | printed | tables 16 to 18 of text.md |
| f_element1 | focal length of element 1 in air |  | 6.186 | mm | 0.0495 | printed | tables 16 to 18 of text.md |
| f_element2 | focal length of element 2 in air |  | -4.313 | mm | 0.0345 | printed | tables 16 to 18 of text.md |
| f_element3 | focal length of element 3 in air |  | 4.578 | mm | 0.0366 | printed | tables 16 to 18 of text.md |
| f_element4 | focal length of element 4 in air |  | -7.114 | mm | 0.0569 | printed | tables 16 to 18 of text.md |
| f_element5 | focal length of element 5 in air |  | -48.01 | mm | 0.384 | printed | tables 16 to 18 of text.md |
| ttl | distance from surface 1 to the image |  | 14.507 | mm | 0.02 | printed | table 16 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Half field: calculated from half of the sensor diagonal, 2.93 mm, and the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
