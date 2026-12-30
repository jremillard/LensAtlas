# Telephoto lens for phones, 5 elements, 16.444 mm, f/2.5

- lens: US11287607B2/embodiment-1
- source: US11287607B2
- example: Embodiment 1, tables 1 to 3 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.444
- f_number: 2.5
- half_field_deg: 9.0
- wavelength_um: 0.5876
- reading: AI

## Description

A narrow-angle lens by AAC Optics for a phone, with a block of glass behind the lens that folds the
light path.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.5 (focal length divided by entrance pupil diameter).
- Half field: 9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.0971 | 4.192 | 1.5439 / 55.95 | asphere |
| 2 | -33.8729 | 1.726 | air | asphere |
| 3 | -3.4779 | 0.608 | 1.6606 / 20.40 | asphere |
| 4 | -18.66 | 0.142 | air | asphere |
| 5 | infinity | 0.911 | air | stop |
| 6 | 19.5727 | 0.505 | 1.6606 / 20.40 | asphere |
| 7 | -150.5595 | 0.191 | air | asphere |
| 8 | -11.673 | 0.354 | 1.6150 / 25.92 | asphere |
| 9 | -8.5682 | 0.05 | air | asphere |
| 10 | 5.4842 | 2.413 | 1.5439 / 55.95 | asphere |
| 11 | 5.712 | 0.5 | air | asphere |
| 12 | infinity | 6 | 1.7725 / 49.60 | prism |
| 13 | infinity | 1.514 | air |  |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | cover glass |
| 15 | infinity | 1.05 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.2816E-07 | 4.3222E-06 | -4.5084E-07 | 0 | 0 | 0 |
| 2 | 0 | 1.6177E-03 | -1.4425E-04 | 3.6718E-06 | 0 | 0 | 0 |
| 3 | -13.727 | 6.8812E-03 | -5.2761E-03 | 1.3593E-03 | -1.7656E-04 | 9.3101E-06 | 0 |
| 4 | 0 | 4.401E-02 | -2.1327E-02 | 5.8907E-03 | -9.9275E-04 | 9.2575E-05 | -3.706E-06 |
| 6 | 0 | 1.7661E-02 | -2.9537E-03 | -3.9329E-03 | 1.6554E-03 | -2.4322E-04 | 1.2047E-05 |
| 7 | 0 | -3.0496E-02 | 3.8217E-02 | -2.273E-02 | 6.5018E-03 | -8.8667E-04 | 4.6794E-05 |
| 8 | 0 | -6.4195E-02 | 7.2619E-02 | -3.3743E-02 | 8.318E-03 | -1.0623E-03 | 5.4614E-05 |
| 9 | -2.138 | -2.1982E-02 | 3.1169E-02 | -1.3072E-02 | 2.6964E-03 | -2.9564E-04 | 1.3248E-05 |
| 10 | 3.9513 | -1.1452E-02 | 2.2362E-03 | -1.4785E-03 | 3.9142E-04 | -5.813E-05 | 3.243E-06 |
| 11 | 5.0606 | -8.6214E-03 | -9.9414E-04 | 6.4323E-04 | -2.8055E-04 | 5.4493E-05 | -4.8542E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.444 | mm | 0.0658 | printed | table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
