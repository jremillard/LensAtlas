# Wide-angle lens, 5 elements, 1.875 mm, f/2.05

- lens: US11307390B2/table-3
- source: US11307390B2
- example: Tables 3 and 4 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.875
- f_number: 2.05
- half_field_deg: 76.75
- wavelength_um: 0.5876
- reading: AI

## Description

A small wide-angle lens with five lenses by Rays Optics, with a filter and a cover glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 76.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.7 | 0.5 | 1.84 / 42.7 |  |
| 2 | 2 | 1.64 | air |  |
| 3 | -2.92 | 2.07 | 1.67 / 20.4 | asphere |
| 4 | -2.72 | 0.15 | air | asphere |
| 5 | infinity | 1.26 | air | stop |
| 6 | 3.94 | 1.76 | 1.50 / 81.5 |  |
| 7 | -2.74 | 0.03 | air |  |
| 8 | 7.08 | 0.38 | 1.68 / 20.4 | asphere |
| 9 | 1.59 | 0.23 | air | asphere |
| 10 | 2.09 | 1.48 | 1.53 / 55.4 | asphere |
| 11 | -13.55 | 0.84 | air | asphere |
| 12 | infinity | 0.21 | 1.52 / 64.1 | filter |
| 13 | infinity | 1.31 | air |  |
| 14 | infinity | 0.45 | air | cover glass |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 1.01 | -2.1E-03 | -8.1E-03 | 1.72E-02 | -1.16E-02 | 3.7E-03 | -4E-04 |
| 4 | 2.846 | -9.5E-03 | 1.643E-01 | -3.476E-01 | 4.049E-01 | -2.326E-01 | 5.32E-02 |
| 8 | 15.579 | -5.66E-02 | 1.46E-02 | -5.9E-03 | 2E-04 | 0 | 0 |
| 9 | -1.139 | -8.36E-02 | 4.16E-02 | -1.21E-02 | 1.2E-03 | 0 | 0 |
| 10 | -1.409 | -4.59E-02 | 1.51E-02 | -9E-04 | -1E-04 | 0 | 0 |
| 11 | 19.948 | -5.6E-03 | -9.1E-03 | 1.03E-02 | -5.4E-03 | 1.5E-03 | -2E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.875 | mm | 0.0075 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
