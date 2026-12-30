# Miniature camera lens, 8 elements, 0.928 mm, f/2.4

- lens: US10234661B2/table-2
- source: US10234661B2
- example: Table 2, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.928
- f_number: 2.4
- half_field_deg: 105
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by HON HAI PRECISION INDUSTRY CO., LTD. from the patent "Wide-angle lens".
It has 8 elements and 10 aspheric surfaces. The focal length is 0.928 mm at f/2.4, with a half field
of 105 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 5.1495 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.73 | 2.5 | 1.806 / 41 | element 1 |
| 2 | 12.87858 | 5.383 | air |  |
| 3 | 16.98542 | 1.734 | 1.804 / 46.6 | element 2 |
| 4 | 7.13069 | 5.372 | air |  |
| 5 | 88.50505 | 1.251 | 1.64 / 60.2 | element 3 |
| 6 | 6.560419 | 4.146 | air |  |
| 7 | -6.76256 | 15.174 | 1.544 / 56 | element 4, asphere |
| 8 | -6.08369 | 10.299 | air | asphere |
| 9 | 4.510926 | 1.767 | 1.589 / 61.3 | element 5, asphere |
| 10 | -4.13438 | 0.772 | air | asphere |
| 11 | -2.80403 | 0.396 | 1.642 / 22.5 | element 6, asphere |
| 12 | 4.123589 | 0.254 | air | asphere |
| 13 | 6.31451 | 1.634 | 1.544 / 56 | element 7, asphere |
| 14 | -3.98513 | 0.815 | air | asphere |
| 15 | -51.5461 | 1.232 | 1.544 / 56 | element 8, asphere |
| 16 | -3.4705 | 0.94 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 7 | -10.6809 | -1.2499E-03 | 5.452E-05 | -2.5913E-06 | -5.8605E-10 | 3.3617E-09 | -7.9402E-11 | 2.3266E-13 |
| 8 | -1.1141 | 4.3187E-04 | -1.7301E-05 | 4.7686E-07 | -8.6265E-09 | 8.5687E-11 | -3.5028E-13 | -2.8881E-17 |
| 9 | 0.6259 | -2.7879E-03 | 1.3347E-03 | -1.6161E-03 | -4.8362E-04 | 9.8651E-05 | 8.8125E-05 | -2.9934E-05 |
| 10 | -5.7268 | -6.4085E-03 | -8.3078E-03 | 3.6193E-04 | 1.1723E-04 | -5.5647E-05 | -2.3557E-05 | 1.0376E-05 |
| 11 | 1.1729 | -1.373E-02 | -3.8986E-03 | -6.9724E-04 | -2.4727E-04 | 1.1841E-04 | -3.3259E-06 | -2.4952E-05 |
| 12 | -9.927 | -1.7317E-03 | 2.5008E-03 | 7.5702E-05 | -8.4228E-05 | -4.0086E-05 | -6.176E-06 | 1.5814E-06 |
| 13 | 3.6819 | 1.0219E-02 | -1.5569E-03 | -2.2327E-04 | 4.3297E-07 | 7.402E-06 | 9.3499E-07 | -3.8732E-07 |
| 14 | -3.4326 | 1.1117E-02 | 1.611E-03 | -4.6525E-04 | -1.2371E-05 | 3.4324E-06 | 5.837E-07 | -2.3495E-08 |
| 15 | 0 | -4.2058E-03 | 5.4013E-04 | 1.1981E-04 | -4.4502E-06 | -1.2977E-07 | 7.2771E-09 | -7.9227E-09 |
| 16 | -20.2715 | -1.3492E-02 | -1.0225E-03 | 1.7097E-04 | 1.7971E-05 | 7.9284E-07 | -9.4129E-08 | -2.559E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.928 | mm | 0.00995 | printed | text.md |
| bf | paraxial focus from the last surface of the table |  | 0.94 | mm | 0.018 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- The F-number, the field and the focal length were added in the second check from the text of the
  patent.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 7 to 16 were missing or had been read wrongly.
