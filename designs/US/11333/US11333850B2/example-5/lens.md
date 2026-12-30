# Telephoto lens for phones, 5 elements, 18.232 mm, f/3

- lens: US11333850B2/example-5
- source: US11333850B2
- example: Example 5, tables 13 to 15 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.232
- f_number: 3.0
- half_field_deg: 8.11
- wavelength_um: 0.5876
- reading: AI

## Description

A narrow-angle lens by AAC Optics for a phone.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 3.0 (focal length divided by entrance pupil diameter).
- Half field: 8.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.6338 | 3 | 1.5286 / 76.98 | asphere |
| 2 | 37.168 | 2.291 | air | asphere |
| 3 | infinity | -0.164 | air | stop |
| 4 | 8.5709 | 1.6 | 1.6613 / 20.37 | asphere |
| 5 | 2.5472 | 0.544 | air | asphere |
| 6 | 4.0194 | 1.101 | 1.5352 / 56.12 | asphere |
| 7 | 7.1774 | 0.394 | air | asphere |
| 8 | 18.3811 | 0.912 | 1.6713 / 19.24 | asphere |
| 9 | -13.0063 | 0.213 | air | asphere |
| 10 | 6.5301 | 0.3 | 1.5445 / 55.99 | asphere |
| 11 | 4.2562 | 0.8 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | cover glass |
| 13 | infinity | 6.226 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.6913E-04 | -1.0175E-05 | 4.4301E-07 | 0 | 0 | 0 |
| 2 | 0 | -1.0421E-03 | 1.1841E-04 | -2.4348E-06 | 0 | 0 | 0 |
| 4 | 0 | -6.5915E-03 | 1.9896E-03 | -3.0722E-04 | 4.8991E-05 | -6.5579E-06 | 3.8459E-07 |
| 5 | 0 | -2.4059E-02 | 1.4442E-02 | -5.506E-03 | 1.9499E-03 | -3.5965E-04 | 2.3541E-05 |
| 6 | 0 | -2.3827E-02 | 1.8746E-02 | -8.6741E-03 | 2.5654E-03 | -3.952E-04 | 2.2751E-05 |
| 7 | 0 | -2.2984E-02 | 3.4147E-02 | -2.3291E-02 | 6.398E-03 | -7.5028E-04 | 3.1669E-05 |
| 8 | 0 | -1.4388E-03 | 2.6652E-02 | -1.9926E-02 | 6.4467E-03 | -1.2797E-03 | 1.4565E-04 |
| 9 | -36.278 | -1.4349E-02 | 3.1476E-02 | -2.3732E-02 | 9.4866E-03 | -2.4612E-03 | 3.2745E-04 |
| 10 | 0 | -9.3016E-02 | 5.0902E-02 | -2.7306E-02 | 9.8976E-03 | -2.4814E-03 | 3.2069E-04 |
| 11 | -10.603 | -6.0636E-02 | 2.5533E-02 | -8.6975E-03 | 1.7905E-03 | -1.7631E-04 | 6.3409E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.232 | mm | 0.0729 | printed | table 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
