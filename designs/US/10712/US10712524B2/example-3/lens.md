# Wide-angle lens with light-absorbing layers, 11 elements, 28.5 mm, f/2.86

- lens: US10712524B2/example-3
- source: US10712524B2
- example: Example 3, table 3 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.5
- f_number: 2.86
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Canon with thin light-absorbing layers inside two cemented lenses. They make
the edge of the light bundle soft, so that blurred points of the background look smooth
(apodization).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number 2.86 (focal length divided by entrance pupil diameter).
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.773 | 2 | 1.60311 / 60.6 |  |
| 2 | 28.865 | 8 | air |  |
| 3 | 117.212 | 4 | 1.77250 / 49.6 |  |
| 4 | -212.879 | 7 | air |  |
| 5 | 84.814 | 1.5 | 1.48749 / 70.2 |  |
| 6 | 19.679 | 10 | air |  |
| 7 | 22.595 | 0 | 2.17627 / 20.7 |  |
| 8 | 22.595 | 3.5 | 1.91082 / 35.3 |  |
| 9 | -45.147 | 1 | 1.73800 / 32.3 |  |
| 10 | 26.917 | 3.5 | air |  |
| 11 | infinity | 4 | air | stop |
| 12 | 111.141 | 1.5 | 1.72916 / 54.7 | asphere |
| 13 | -73.101 | 3.5 | air |  |
| 14 | -13.184 | 0 | 2.17627 / 20.7 |  |
| 15 | -13.184 | 1.5 | 1.74000 / 28.3 |  |
| 16 | -132.829 | 4.5 | 1.69680 / 55.5 |  |
| 17 | -17.844 | 0.8 | air |  |
| 18 | -53.671 | 3.2 | 1.58313 / 59.4 | asphere |
| 19 | -18.948 | 38 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 12 | 0 | -1.97147E-06 | 7.551E-07 | -6.86045E-08 | 3.22052E-09 | -8.43297E-11 | 1.16714E-12 | -6.65766E-15 |
| 18 | 0 | -2.5E-05 | 4.2E-08 | -6E-10 | 2E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.5 | mm | 0.114 | printed | Example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens has two layers of a light-absorbing material (index 2.17627), at surfaces 7 and 14, whose
  thickness grows from the axis to the edge (table "Thickness distribution of light absorption
  portion" in text.md) and is below 0.001 mm. They work like a filter with a soft edge. The table
  prints their thickness as 0.00.
- The table was read by an AI from the text of the patent and traced before it was taken.
