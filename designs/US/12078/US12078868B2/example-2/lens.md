# Folded phone camera lens, 5 elements, 15.001 mm, f/2.727

- lens: US12078868B2/example-2
- source: US12078868B2
- example: Example 2, in text.md
- type: folded phone camera lens
- elements: 5
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.001
- f_number: 2.727
- half_field_deg: 11.05
- wavelength_um: 0.5876
- reading: AI

## Description

A folded phone camera lens by Corephotonics Ltd. from the patent "Folded camera lens designs". It
has 5 elements and ten surfaces with Forbes Qcon polynomials. The focal length is 15.001 mm at f/2.727, with a half
field of 11.05 degrees. A mirror in front of it turns the light by 90 degrees, so that the lens lies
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
- Stop: -1.097 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.845 | 2.374 | 1.516 / 64.06 | element 1, Forbes Qcon |
| 2 | -17.752 | 0.989 | air | Forbes Qcon |
| 3 | -16.427 | 0.385 | 1.64 / 23.523 | element 2, Forbes Qcon |
| 4 | 3.518 | 0.512 | air | Forbes Qcon |
| 5 | -21.654 | 0.905 | 1.64 / 23.523 | element 3, Forbes Qcon |
| 6 | -12.955 | 0.215 | air | Forbes Qcon |
| 7 | 7.957 | 0.951 | 1.64 / 23.523 | element 4, Forbes Qcon |
| 8 | -29.721 | 0.272 | air | Forbes Qcon |
| 9 | -4.061 | 0.252 | 1.535 / 55.664 | element 5, Forbes Qcon |
| 10 | -6.584 | 6.907 | air | Forbes Qcon |
| 11 | infinity | 0.21 | 1.517 / 64.167 | plate |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.074 | 2.813 | -2.93E-02 | -3.38E-03 | -7.24E-04 | -1.58E-04 | -4.67E-05 | -5.95E-06 |
| 2 | -14.808 | 2.456 | 1.35E-01 | -9.43E-03 | 6.14E-04 | -5.91E-05 | 6.47E-06 | 2.94E-06 |
| 3 | -260.952 | 2.038 | 3.85E-02 | 1.69E-03 | -1.58E-03 | 9.57E-04 | -2.9E-04 | 8.48E-05 |
| 4 | 0.865 | 1.803 | 1.21E-02 | 1.04E-02 | -4E-04 | 7.26E-04 | -1.63E-04 | -1.71E-05 |
| 5 | 118.036 | 2.901 | 3.26E-01 | -4.74E-01 | -1.21E-01 | 1.12E-02 | 2.07E-02 | 2.56E-03 |
| 6 | -91.61 | 1.824 | 1.84E-01 | -1.92E-02 | 4.09E-03 | -3.58E-03 | 3.8E-04 | 1.15E-04 |
| 7 | -0.881 | 1.858 | 1.38E-02 | -2.6E-03 | 8.05E-03 | -3.43E-03 | 3.72E-04 | 1.36E-04 |
| 8 | 178.397 | 1.885 | -5.13E-02 | 1.21E-02 | 3.82E-03 | -1.39E-03 | -2.96E-04 | 2.58E-04 |
| 9 | -6.965 | 1.883 | 4.37E-02 | -1.76E-02 | 1.08E-03 | -5.19E-04 | -4.49E-04 | 2.28E-04 |
| 10 | -4.71 | 1.939 | 1.13E-01 | -2.82E-02 | 1.39E-03 | 3.11E-04 | -2.07E-04 | 2.98E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.001 | mm | 0.06 | printed | tables 4 to 6 of text.md |
| f_element1 | focal length of element 1 in air |  | 6.359 | mm | 0.0509 | printed | tables 4 to 6 of text.md |
| f_element2 | focal length of element 2 in air |  | -4.495 | mm | 0.036 | printed | tables 4 to 6 of text.md |
| f_element3 | focal length of element 3 in air |  | 48.439 | mm | 0.388 | printed | tables 4 to 6 of text.md |
| f_element4 | focal length of element 4 in air |  | 9.909 | mm | 0.0793 | printed | tables 4 to 6 of text.md |
| f_element5 | focal length of element 5 in air |  | -20.537 | mm | 0.164 | printed | tables 4 to 6 of text.md |
| ttl | distance from surface 1 to the image |  | 14.472 | mm | 0.02 | printed | table 4 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Half field: calculated from half of the sensor diagonal, 2.93 mm, and the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
