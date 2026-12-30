# Zoom lens for a digital camera, f = 6.3 to 63 mm

- lens: US7149038B2/embodiment
- source: US7149038B2
- example: Table 1 with the aspheric constants, FIGS. 1 to 3
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.3 to 63
- f_number: 1.85 to 2.63
- half_field_deg: 3.31 to 29.95
- wavelength_um: 0.5876
- reading: AI

## Description

A tenfold zoom lens by the Industrial Technology Research Institute of Taiwan for sensors of 1/2.5
inch. Four groups: positive, negative, positive, positive. The first one stands still. Only nine
lenses, two of them with aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d13 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.3 | 1.85 | 29.95 | 0.1 | 17.67684 | 10.77885 | 2.00539 | 1.42874 |
| 2 | 32.3 | 2.22 | 6.37 | 13.74102 | 4.03583 | 4.76907 | 0.82957 | 8.61434 |
| 3 | 63 | 2.63 | 3.31 | 16.77684 | 1 | 1 | 0.5 | 12.71297 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.68147 | 2 | 1.755201 / 27.5795 |  |
| 2 | 26.46925 | 5.102059 | 1.587712 / 80 |  |
| 3 | -128.90094 | 0.1 | air |  |
| 4 | 25.12075 | 2.839391 | 1.600431 / 61.3966 |  |
| 5 | 56.37644 | d5 | air |  |
| 6 | 42.47046 | 1 | 1.773 / 49.6 |  |
| 7 | 9.24027 | 4.967505 | air |  |
| 8 | -11.58133 | 0.8 | 1.678 / 55.5 |  |
| 9 | 10.55698 | 2.470402 | 1.805 / 25.4 |  |
| 10 | -4127.2188 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 7.30088 | 2.389927 | 1.603 / 60 | asphere |
| 13 | 10.78903 | d13 | air | asphere |
| 14 | 9.02174 | 1.812612 | 1.805 / 25.4 |  |
| 15 | 5.09045 | 5.52336 | 1.516 / 64.1 |  |
| 16 | -63.75409 | d16 | air | asphere |
| 17 | infinity | 5.801558 | 1.516 / 64.1 | filter and cover plate |
| 18 | infinity | 8.203371 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | -0.074951 | -3.07652E-05 | -2.7326E-07 | 4.69603E-08 | 1.73168E-09 | 1.01031E-11 |
| 13 | 1.412372 | 1.0506E-05 | -2.31448E-06 | 2.50695E-07 | -4.67747E-09 | 1.97908E-10 |
| 16 | 19.439153 | 3.82652E-04 | 4.48071E-06 | -1.61168E-07 | 5.81923E-09 | 5.31172E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3 | mm | 0.0252 | printed | zoom data |
| f_2 | focal length | position 2 | 32.3 | mm | 0.129 | printed | zoom data |
| f_3 | focal length | position 3 | 63 | mm | 0.252 | printed | zoom data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance 8.203371 is printed for all three positions. The trace gives 8.22, 8.16 and
  8.14.
- With the stop closed to F/4 the light on the axis comes together within 0.002 mm at all three
  positions. With the printed F-numbers 1.85 to 2.63 the rays at the edge miss the point by 0.3 mm
  and more. No change of one sign or power of ten in the aspheric terms repairs that, so either the
  last digits of the terms of surfaces 12 and 13 are off or the edge of the beam is cut off in the
  real lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
