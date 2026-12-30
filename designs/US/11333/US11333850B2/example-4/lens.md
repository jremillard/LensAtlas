# Telephoto lens for phones, 5 elements, 19.191 mm, f/3

- lens: US11333850B2/example-4
- source: US11333850B2
- example: Example 4, tables 10 to 12 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.191
- f_number: 3.0
- half_field_deg: 7.705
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
- Half field: 7.705 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.9266 | 2.999 | 1.5286 / 76.98 | asphere |
| 2 | 44.892 | 1.77 | air | asphere |
| 3 | infinity | 0.824 | air | stop |
| 4 | 14.6254 | 1.6 | 1.6613 / 20.37 | asphere |
| 5 | 2.9328 | 0.103 | air | asphere |
| 6 | 2.8431 | 0.914 | 1.5352 / 56.12 | asphere |
| 7 | 3.4941 | 0.511 | air | asphere |
| 8 | 10.3101 | 1.126 | 1.6713 / 19.24 | asphere |
| 9 | -14.6011 | 0.161 | air | asphere |
| 10 | 16.3533 | 0.49 | 1.5445 / 55.99 | asphere |
| 11 | 7.4995 | 0.8 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | cover glass |
| 13 | infinity | 6.492 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.1327E-04 | -7.8884E-06 | -3.1676E-07 | 0 | 0 | 0 |
| 2 | 0 | -5.5231E-04 | 2.6008E-05 | -2.8528E-07 | 0 | 0 | 0 |
| 4 | 0 | -2.7494E-03 | 5.878E-04 | -8.2839E-05 | 4.7121E-05 | -1.0575E-05 | 7.715E-07 |
| 5 | 0 | -1.5718E-02 | 2.8353E-02 | -2.9765E-02 | 1.5017E-02 | -3.3756E-03 | 2.7544E-04 |
| 6 | 0 | -1.7921E-02 | 4.2267E-02 | -4.2485E-02 | 1.9769E-02 | -4.1756E-03 | 3.2027E-04 |
| 7 | 0 | -1.4853E-02 | 3.3015E-02 | -2.4876E-02 | 8.7251E-03 | -1.3489E-03 | 7.5259E-05 |
| 8 | 0 | -1.4285E-02 | 2.1544E-02 | -1.28E-02 | 4.4327E-03 | -1.0027E-03 | 1.3313E-04 |
| 9 | -36.278 | -3.3741E-02 | 4.0271E-02 | -2.6146E-02 | 1.0548E-02 | -2.7799E-03 | 3.4972E-04 |
| 10 | 0 | -6.0249E-02 | 4.6238E-02 | -2.8112E-02 | 1.0785E-02 | -2.7528E-03 | 3.3248E-04 |
| 11 | -14.844 | -2.6359E-02 | 7.6381E-03 | -2.4431E-03 | 3.7269E-04 | -2.3362E-05 | 4.47E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.191 | mm | 0.0768 | printed | table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
