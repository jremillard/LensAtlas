# Wide-angle lens, 5 elements, 1.84 mm, f/2.05

- lens: US11307390B2/table-1
- source: US11307390B2
- example: Tables 1 and 2 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.84
- f_number: 2.05
- half_field_deg: 77.7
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
- Half field: 77.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.63 | 0.5 | 1.89 / 40.8 |  |
| 2 | 2 | 1.59 | air |  |
| 3 | -3.06 | 2.21 | 1.67 / 20.4 | asphere |
| 4 | -2.41 | 0.12 | air | asphere |
| 5 | infinity | 0.35 | air | stop |
| 6 | 8.23 | 1.68 | 1.50 / 81.5 |  |
| 7 | -2.49 | 0.1 | air |  |
| 8 | 6.51 | 0.5 | 1.68 / 20.4 | asphere |
| 9 | 1.36 | 0.16 | air | asphere |
| 10 | 2.01 | 1.76 | 1.53 / 55.4 | asphere |
| 11 | -4.61 | 0.1 | air | asphere |
| 12 | infinity | 0.21 | 1.52 / 64.1 | filter |
| 13 | infinity | 2.28 | air |  |
| 14 | infinity | 0.45 | air | cover glass |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 1.623 | -2.79E-02 | 7.1E-02 | -1.136E-01 | 5.14E-02 | 2.52E-02 | -1.54E-02 | -1.05E-02 | 4.9E-03 | 1.3E-03 | -8E-04 | 1.5E-03 | -8E-04 |
| 4 | 1.643 | 2.86E-02 | -7.47E-02 | 1.437E-01 | -4.22E-02 | -5.21E-02 | 1E-02 | 2.44E-02 | 1.09E-02 | -1.6E-03 | -8.6E-03 | -6.6E-03 | 5.8E-03 |
| 8 | 14.975 | -2.32E-02 | -4.49E-02 | -3.25E-02 | 3.96E-02 | 7.8E-03 | -1.49E-02 | -2.6E-03 | 6E-04 | 3E-04 | 1.3E-03 | 2E-04 | -4E-04 |
| 9 | -1.179 | -2.21E-02 | -1.293E-01 | 5.2E-03 | 9.53E-02 | 3E-04 | -5.23E-02 | 1E-04 | 1.7E-02 | -1E-04 | -3.1E-03 | 0 | 2E-04 |
| 10 | -0.637 | -1.67E-02 | -5.17E-02 | -9.7E-03 | 3.5E-02 | 1.6E-03 | -5.6E-03 | -7E-04 | -3E-03 | 2E-04 | 1.5E-03 | 0 | -2E-04 |
| 11 | -1.521 | 1.67E-02 | -3.64E-02 | 2.2E-02 | 6.6E-03 | -2.7E-03 | -8.4E-03 | 3E-04 | 4.4E-03 | 1E-04 | -1E-03 | 0 | 1E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.84 | mm | 0.00736 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
