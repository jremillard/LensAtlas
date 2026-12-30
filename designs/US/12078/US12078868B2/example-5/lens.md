# Folded phone camera lens, 5 elements, 12.02 mm, f/2.671

- lens: US12078868B2/example-5
- source: US12078868B2
- example: Example 5, in text.md
- type: folded phone camera lens
- elements: 5
- surfaces: Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.02
- f_number: 2.671
- half_field_deg: 12.3
- wavelength_um: 0.5876
- reading: AI

## Description

A folded phone camera lens by Corephotonics Ltd. from the patent "Folded camera lens designs". It
has 5 elements and ten surfaces with Forbes Qcon polynomials. The focal length is 12.02 mm at f/2.671, with a half field
of 12.3 degrees. A mirror in front of it turns the light by 90 degrees, so that the lens lies flat
in the phone.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Forbes Qcon asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + u⁴ (sum of Q_m Qcon_m(u²)), with u =
  r/r_norm. Qcon_m(x) is the Jacobi polynomial P_m^(0,4)(2x - 1): Qcon_0 = 1, Qcon_1 = 6x - 5 and so
  on.

## System

- Object at infinity.
- Stop: -1.215 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.692 | 2.587 | 1.516 / 64.06 | element 1, Forbes Qcon |
| 2 | -15.936 | 0.181 | air | Forbes Qcon |
| 3 | -9.317 | 0.339 | 1.64 / 23.523 | element 2, Forbes Qcon |
| 4 | 3.768 | 0.548 | air | Forbes Qcon |
| 5 | -3.081 | 0.344 | 1.64 / 23.523 | element 3, Forbes Qcon |
| 6 | -2.818 | 0.058 | air | Forbes Qcon |
| 7 | -12.05 | 0.443 | 1.64 / 23.523 | element 4, Forbes Qcon |
| 8 | -4.679 | 0.052 | air | Forbes Qcon |
| 9 | -6.654 | 0.252 | 1.535 / 55.664 | element 5, Forbes Qcon |
| 10 | -1131.9 | 5.702 | air | Forbes Qcon |
| 11 | infinity | 0.21 | 1.516 / 64.06 | plate |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.175 | 2.254 | -4.8E-02 | -7.31E-03 | -1.54E-03 | -3.16E-04 | -7.65E-05 | -1.79E-05 |
| 2 | -69.109 | 2.024 | 2.01E-01 | 3.26E-02 | 2.49E-02 | 8.8E-03 | 3.07E-03 | 2.76E-04 |
| 3 | 8.691 | 1.742 | 3.57E-02 | -1.4E-02 | 2.26E-03 | -8.42E-04 | 3.43E-04 | -3.22E-04 |
| 4 | 3.284 | 1.772 | 1.82E-01 | 8.25E-02 | 4.37E-02 | 1.9E-02 | 6.76E-03 | 5.25E-04 |
| 5 | -21.369 | 2.072 | 2.11E-01 | -5.55E-02 | -4.95E-04 | 5.96E-02 | 3.38E-02 | 1E-02 |
| 6 | -9.992 | 1.511 | 7.69E-02 | -1.67E-02 | 5.04E-03 | -1.17E-03 | -1.05E-03 | 4.58E-05 |
| 7 | 58.607 | 2.093 | -2.42E-01 | 1.14E-01 | 8.63E-02 | -2.04E-03 | 1.4E-02 | 7.34E-03 |
| 8 | -26.27 | 2.694 | -7.16E-01 | 4.52E-01 | -1.2E-01 | 1.99E-02 | 1.3E-01 | 6.23E-02 |
| 9 | -100.55 | 2.547 | -2.11E+00 | -2.56E-02 | -1.63E-01 | 8.43E-03 | 4.58E-02 | 3.64E-02 |
| 10 | 99.618 | 2.013 | -6.2E-01 | -2.06E-03 | -9.25E-03 | 8.76E-03 | 1.55E-03 | 1.46E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.02 | mm | 0.048 | printed | tables 13 to 15 of text.md |
| f_element1 | focal length of element 1 in air |  | 4.681 | mm | 0.0374 | printed | tables 13 to 15 of text.md |
| f_element2 | focal length of element 2 in air |  | -4.152 | mm | 0.0332 | printed | tables 13 to 15 of text.md |
| f_element3 | focal length of element 3 in air |  | 34.206 | mm | 0.274 | printed | tables 13 to 15 of text.md |
| f_element4 | focal length of element 4 in air |  | 11.682 | mm | 0.0935 | printed | tables 13 to 15 of text.md |
| f_element5 | focal length of element 5 in air |  | -12.516 | mm | 0.1 | printed | tables 13 to 15 of text.md |
| ttl | distance from surface 1 to the image |  | 11.216 | mm | 0.02 | printed | table 13 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Half field: calculated from half of the sensor diagonal, 2.62 mm, and the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
