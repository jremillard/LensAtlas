# Telephoto lens for phones, 5 elements, 19.154 mm, f/3.3

- lens: US11333850B2/example-1
- source: US11333850B2
- example: Example 1, tables 1 to 3 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.154
- f_number: 3.3
- half_field_deg: 7.695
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
- F-number 3.3 (focal length divided by entrance pupil diameter).
- Half field: 7.695 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.3832 | 2.5 | 1.5831 / 59.39 | asphere |
| 2 | 21.7182 | 0.633 | air | asphere |
| 3 | infinity | 2.553 | air | stop |
| 4 | -6.619 | 0.441 | 1.6713 / 19.24 | asphere |
| 5 | 8.4028 | 0.05 | air | asphere |
| 6 | 3.1829 | 2.5 | 1.5445 / 55.99 | asphere |
| 7 | 4.7509 | 0.401 | air | asphere |
| 8 | 12.3914 | 0.916 | 1.6150 / 25.92 | asphere |
| 9 | -3.192 | 0.057 | air | asphere |
| 10 | -3.1774 | 0.5 | 1.5445 / 55.99 | asphere |
| 11 | 21.1769 | 0.8 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | cover glass |
| 13 | infinity | 5.762 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.321E-05 | -3.1004E-05 | -1.4656E-06 | 0 | 0 | 0 |
| 2 | 0 | 4.4857E-04 | -2.0018E-04 | 8.1278E-06 | 0 | 0 | 0 |
| 4 | 0 | 3.6851E-02 | -2.3629E-02 | 1.1555E-02 | -4.1595E-03 | 8.9525E-04 | -7.9559E-05 |
| 5 | 0 | 1.4282E-03 | 1.9392E-02 | -1.1086E-02 | 1.3609E-03 | 3.4644E-04 | -6.5173E-05 |
| 6 | 0 | -4.861E-02 | 5.4635E-02 | -2.9567E-02 | 8.2089E-03 | -1.1991E-03 | 8.0886E-05 |
| 7 | 0 | -1.62E-02 | 1.1886E-02 | 4.2604E-03 | -4.2081E-03 | 9.112E-04 | -6.2104E-05 |
| 8 | 0 | -1.5654E-02 | -3.277E-03 | 1.1585E-02 | -6.0479E-03 | 1.1384E-03 | -7.1521E-05 |
| 9 | -0.34576 | -7.3544E-03 | -4.6987E-02 | 6.3636E-02 | -3.0669E-02 | 5.8239E-03 | -2.8329E-04 |
| 10 | 0 | -1.735E-02 | -4.477E-02 | 7.3636E-02 | -3.8437E-02 | 7.9357E-03 | -4.6485E-04 |
| 11 | 39.91 | -1.4998E-02 | 1.0836E-03 | 4.0597E-03 | -2.7555E-03 | 6.3867E-04 | -4.7988E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.154 | mm | 0.0766 | printed | table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
