# Folded phone camera lens, 5 elements, 16.142 mm, f/2.612

- lens: US12078868B2/example-7
- source: US12078868B2
- example: Example 7, in text.md
- type: folded phone camera lens
- elements: 5
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.142
- f_number: 2.612
- half_field_deg: 10.29
- wavelength_um: 0.5876
- reading: AI

## Description

A folded phone camera lens by Corephotonics Ltd. from the patent "Folded camera lens designs". It
has 5 elements and eight surfaces with Forbes Qcon polynomials. The focal length is 16.142 mm at f/2.612, with a half
field of 10.29 degrees. A mirror in front of it turns the light by 90 degrees, so that the lens lies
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
- Stop: -1.442 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.945 | 1.865 | 1.589 / 61.248 | element 1 |
| 2 | 17.262 | 1.965 | air |  |
| 3 | -4.663 | 0.629 | 1.636 / 23.972 | element 2, Forbes Qcon |
| 4 | 4.419 | 0.185 | air | Forbes Qcon |
| 5 | 2.756 | 1.192 | 1.535 / 55.664 | element 3, Forbes Qcon |
| 6 | 27.278 | 0.319 | air | Forbes Qcon |
| 7 | -11.519 | 0.575 | 1.535 / 55.664 | element 4, Forbes Qcon |
| 8 | 4.1 | 0.055 | air | Forbes Qcon |
| 9 | 3.251 | 0.718 | 1.636 / 23.972 | element 5, Forbes Qcon |
| 10 | 37.292 | 6.749 | air | Forbes Qcon |
| 11 | infinity | 0.21 | 1.517 / 64.167 | plate |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---|---|---|---|---|---|---|---|
| 3 | -6.573 | 2.16 | 6.88E-02 | 2.54E-03 | -7.99E-04 | 3.8E-04 | -1.1E-05 | 1.47E-06 |
| 4 | -7.356 | 1.85 | 1.42E-01 | 2.3E-02 | 3.12E-03 | 1.37E-03 | 6.79E-06 | -8.67E-07 |
| 5 | -3.503 | 1.91 | 1.23E-01 | 2.61E-03 | 1.79E-03 | 1.53E-03 | 1.5E-05 | -2E-06 |
| 6 | 16.927 | 1.84 | 8.37E-02 | -1.69E-02 | -1.54E-03 | -1.01E-04 | -1.93E-10 | 1.09E-10 |
| 7 | -52.143 | 1.75 | -3.24E-02 | 4.94E-03 | -9.1E-04 | -9.67E-04 | -2.75E-06 | 3.61E-07 |
| 8 | -7.394 | 1.75 | 1.79E-02 | 3.64E-03 | 3.21E-03 | -1.54E-03 | 7.37E-06 | -9.61E-07 |
| 9 | -4.914 | 1.79 | 6.31E-02 | 2.69E-03 | 4.54E-03 | -4.47E-04 | 1.06E-05 | -1.4E-06 |
| 10 | -436.851 | 1.76 | 3.81E-02 | 5.36E-03 | 1.79E-03 | 6.74E-04 | 4.44E-07 | -5.18E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.142 | mm | 0.065 | printed | tables 19 to 21 of text.md |
| f_element1 | focal length of element 1 in air |  | 8.251 | mm | 0.066 | printed | tables 19 to 21 of text.md |
| f_element2 | focal length of element 2 in air |  | -3.476 | mm | 0.0278 | printed | tables 19 to 21 of text.md |
| f_element3 | focal length of element 3 in air |  | 5.637 | mm | 0.0451 | printed | tables 19 to 21 of text.md |
| f_element4 | focal length of element 4 in air |  | -5.582 | mm | 0.0447 | printed | tables 19 to 21 of text.md |
| f_element5 | focal length of element 5 in air |  | 5.558 | mm | 0.0445 | printed | tables 19 to 21 of text.md |
| ttl | distance from surface 1 to the image |  | 14.963 | mm | 0.02 | printed | table 19 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Half field: calculated from half of the sensor diagonal, 2.93 mm, and the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
