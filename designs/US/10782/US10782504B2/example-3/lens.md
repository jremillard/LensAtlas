# Miniature camera lens, 6 elements, 4.326 mm, f/1.6

- lens: US10782504B2/example-3
- source: US10782504B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.326
- f_number: 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.326 mm at f/1.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 1.6 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2000 | 0.5155 | 1.546 / 56.09 | element 1, asphere |
| 2 | 4.8584 | 0.2492 | air | asphere |
| 3 | 4.3005 | 0.5673 | 1.546 / 56.09 | element 2, asphere |
| 4 | -5.7401 | 0.02 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 7.2235 | 0.24 | 1.667 / 20.35 | element 3, asphere |
| 7 | 2.3524 | 0.5225 | air | asphere |
| 8 | 83.6139 | 0.427 | 1.656 / 21.53 | element 4, asphere |
| 9 | -65.5350 | 0.3574 | air | asphere |
| 10 | 3.0298 | 0.4967 | 1.656 / 21.53 | element 5, asphere |
| 11 | 3.1564 | 0.3141 | air | asphere |
| 12 | 1.5205 | 0.3902 | 1.537 / 55.71 | element 6, asphere |
| 13 | 1.0851 | 0.2201 | air | asphere |
| 14 | infinity | 0.21 | 1.518 / 64.20 | filter or cover glass |
| 15 | infinity | 0.6535 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0659 | -1.18E-02 | -1E-03 | -1.82E-02 | 2.23E-02 | -1.87E-02 | 9.3E-03 | -1.8E-03 |
| 2 | -1.9795 | -3.59E-02 | -1.2E-02 | 1.84E-02 | -1.8E-02 | 1.68E-02 | -6.4E-03 | 8E-04 |
| 3 | -2.2607 | -1.72E-02 | -1.8E-03 | -4.4E-03 | 1.51E-02 | -5.9E-03 | -2E-04 | -1E-04 |
| 4 | -44.3319 | 6.87E-02 | -3.343E-01 | 5.323E-01 | -5.127E-01 | 3.004E-01 | -9.84E-02 | 1.36E-02 |
| 6 | 31.2128 | 5.3E-03 | -2.074E-01 | 3.002E-01 | -2.182E-01 | 7.73E-02 | -3.6E-03 | -3.7E-03 |
| 7 | -8.7788 | 4.2E-03 | 3.73E-02 | -9.56E-02 | 1.311E-01 | -7.93E-02 | 1.74E-02 | 1.8E-03 |
| 8 | 0 | -2.99E-02 | -5.54E-02 | 2.747E-01 | -5.854E-01 | 7.101E-01 | -5.035E-01 | 1.942E-01 |
| 9 | 0 | -7.96E-02 | -1.2E-03 | 8.98E-02 | -1.307E-01 | 1.029E-01 | -4.44E-02 | 9.7E-03 |
| 10 | -5.9984 | -4.78E-02 | 2.6E-03 | -3E-02 | 2.8E-02 | -1.64E-02 | 6E-03 | 0 |
| 11 | -49.3158 | 2.37E-02 | -3.37E-02 | 2.9E-03 | 4.5E-03 | -2.7E-03 | 8E-04 | 0 |
| 12 | -10.2282 | -3.072E-01 | 1.406E-01 | -2.97E-02 | 1.2E-03 | 9E-04 | -2E-04 | 0 |
| 13 | -5.1695 | -2.02E-01 | 1.169E-01 | -5.27E-02 | 1.69E-02 | -3.5E-03 | 4E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.326 | mm | 0.0173 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 1.4 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
