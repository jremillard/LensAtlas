# Folded phone camera lens, 5 elements, 14.955 mm, f/2.69

- lens: US12078868B2/example-8
- source: US12078868B2
- example: Example 8, in text.md
- type: folded phone camera lens
- elements: 5
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.955
- f_number: 2.69
- half_field_deg: 11.09
- wavelength_um: 0.5876
- reading: AI

## Description

A folded phone camera lens by Corephotonics Ltd. from the patent "Folded camera lens designs". It
has 5 elements and eight surfaces with Forbes Qcon polynomials. The focal length is 14.955 mm at f/2.69, with a half
field of 11.09 degrees. A mirror in front of it turns the light by 90 degrees, so that the lens lies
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
- Stop: -1.179 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.758 | 2.129 | 1.589 / 61.248 | element 1 |
| 2 | 16.982 | 1.451 | air |  |
| 3 | -4.844 | 0.527 | 1.64 / 23.523 | element 2, Forbes Qcon |
| 4 | 6.532 | 0.152 | air | Forbes Qcon |
| 5 | 4.374 | 1.014 | 1.535 / 55.664 | element 3, Forbes Qcon |
| 6 | 49.355 | 0.114 | air | Forbes Qcon |
| 7 | 26.407 | 1.736 | 1.64 / 23.523 | element 4, Forbes Qcon |
| 8 | -4.746 | 0.095 | air | Forbes Qcon |
| 9 | -4.779 | 0.273 | 1.535 / 55.664 | element 5, Forbes Qcon |
| 10 | 14.063 | 5.856 | air | Forbes Qcon |
| 11 | infinity | 0.21 | 1.517 / 64.167 | plate |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---|---|---|---|---|---|---|---|
| 3 | -2.296 | 1.858 | 9.41E-02 | -1.97E-03 | 1.5E-05 | 2.73E-05 | -1.1E-05 | 1.47E-06 |
| 4 | 9.483 | 1.661 | -9.79E-03 | 3.07E-03 | 1.9E-05 | 4.84E-05 | 6.79E-06 | -8.67E-07 |
| 5 | -2.619 | 1.663 | -2.79E-02 | -1.64E-03 | -1.57E-05 | -5.52E-07 | 1.5E-05 | -2E-06 |
| 6 | 10.398 | 1.63 | 2.56E-04 | -6.63E-03 | -2.34E-05 | -6.37E-05 | -1.93E-10 | 1.09E-10 |
| 7 | -367.355 | 1.63 | -4.47E-02 | -1.13E-04 | 4.08E-04 | -1.35E-05 | -2.75E-06 | 3.61E-07 |
| 8 | -10.13 | 1.667 | -7.09E-02 | -1.51E-03 | 5.65E-07 | -4.95E-05 | 7.37E-06 | -9.61E-07 |
| 9 | -10.587 | 1.647 | -8.62E-02 | -2.59E-03 | 2.61E-05 | -8.81E-05 | 1.06E-05 | -1.4E-06 |
| 10 | -9.745 | 1.659 | -4.1E-02 | 9.88E-04 | 5.35E-05 | 4.08E-05 | 4.44E-07 | -5.18E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.955 | mm | 0.06 | printed | tables 22 to 24 of text.md |
| f_element1 | focal length of element 1 in air |  | 7.731 | mm | 0.0618 | printed | tables 22 to 24 of text.md |
| f_element2 | focal length of element 2 in air |  | -4.271 | mm | 0.0342 | printed | tables 22 to 24 of text.md |
| f_element3 | focal length of element 3 in air |  | 8.905 | mm | 0.0712 | printed | tables 22 to 24 of text.md |
| f_element4 | focal length of element 4 in air |  | 6.428 | mm | 0.0514 | printed | tables 22 to 24 of text.md |
| f_element5 | focal length of element 5 in air |  | -6.636 | mm | 0.0531 | printed | tables 22 to 24 of text.md |
| ttl | distance from surface 1 to the image |  | 14.056 | mm | 0.02 | printed | table 22 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Half field: calculated from half of the sensor diagonal, 2.93 mm, and the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
