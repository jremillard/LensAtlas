# Telephoto lens for phones, 5 elements, 19.176 mm, f/3.3

- lens: US11333850B2/example-2
- source: US11333850B2
- example: Example 2, tables 4 to 6 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.176
- f_number: 3.3
- half_field_deg: 7.68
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
- Half field: 7.68 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.228 | 3 | 1.5831 / 59.39 | asphere |
| 2 | 49.0256 | 1.335 | air | asphere |
| 3 | infinity | 1.827 | air | stop |
| 4 | -6.061 | 0.518 | 1.6713 / 19.24 | asphere |
| 5 | 6.82 | 0.056 | air | asphere |
| 6 | 3.1929 | 2 | 1.5445 / 55.99 | asphere |
| 7 | 3.2923 | 0.08 | air | asphere |
| 8 | 3.5453 | 1.8 | 1.6150 / 25.92 | asphere |
| 9 | -5.9064 | 0.334 | air | asphere |
| 10 | -3.6708 | 0.5 | 1.5445 / 55.99 | asphere |
| 11 | 112.6758 | 0.8 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | cover glass |
| 13 | infinity | 5.703 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.4573E-04 | -2.3619E-05 | -2.2356E-06 | 0 | 0 | 0 |
| 2 | 0 | -1.2507E-04 | -1.9404E-04 | 6.9826E-06 | 0 | 0 | 0 |
| 4 | 0 | 4.1561E-02 | -3.0326E-02 | 1.4867E-02 | -4.9911E-03 | 9.8377E-04 | -8.1257E-05 |
| 5 | 0 | 2.384E-02 | -1.921E-02 | 1.4303E-02 | -7.1542E-03 | 1.7318E-03 | -1.4938E-04 |
| 6 | 0 | -2.8673E-02 | 1.478E-02 | -6.7866E-04 | -2.3425E-03 | 7.2188E-04 | -5.7398E-05 |
| 7 | 0 | -1.5348E-02 | 5.4533E-03 | 7.1885E-04 | -1.0018E-03 | 1.944E-04 | -1.1297E-05 |
| 8 | 0 | -1.0561E-03 | -1.2763E-03 | 4.4811E-04 | -5.8909E-05 | 3.3389E-06 | -6.8146E-08 |
| 9 | -5.2532 | 1.055E-02 | -4.8672E-03 | -3.1453E-03 | 2.5245E-03 | -5.3954E-04 | 3.8563E-05 |
| 10 | 0 | 8.8046E-03 | -3.8403E-03 | -1.0021E-02 | 1.0146E-02 | -3.6234E-03 | 4.6448E-04 |
| 11 | 89.311 | 3.1166E-03 | -1.1844E-02 | 9.6599E-03 | -3.6779E-03 | 6.4989E-04 | -4.1728E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.176 | mm | 0.0767 | printed | table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
