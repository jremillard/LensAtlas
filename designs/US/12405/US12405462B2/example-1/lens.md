# Wide-angle lens, 14 elements, 34.2 mm, f/1.45

- lens: US12405462B2/example-1
- source: US12405462B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.2
- f_number: 1.45
- half_field_deg: 32.32
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Canon from a patent on optical systems. It has 14 elements and 2 aspheric
surfaces. The focal length is 34.2 mm at f/1.45, with a half field of 32.32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.959 | 3 | 1.58313 / 59.4 | element 1 |
| 2 | 29.142 | 9.62 | air | asphere |
| 3 | 462.7 | 1.7 | 1.48749 / 70.2 | element 2 |
| 4 | 30.589 | 8.76 | air |  |
| 5 | -260.307 | 5.37 | 1.91082 / 35.2 | element 3 |
| 6 | -64.211 | 4.42 | air |  |
| 7 | -39.173 | 1.65 | 1.6134 / 44.3 | element 4 |
| 8 | 1166.558 | 0.15 | air |  |
| 9 | 122.591 | 3.28 | 1.91082 / 35.2 | element 5 |
| 10 | -1275.641 | 0.2 | air |  |
| 11 | 69.589 | 12.3 | 1.59522 / 67.7 | element 6 |
| 12 | -34.452 | 1.7 | 1.738 / 32.3 | element 7 |
| 13 | -54.993 | 8.53 | air |  |
| 14 | 47.307 | 6.26 | 1.91082 / 35.2 | element 8 |
| 15 | -310.702 | 0.15 | air |  |
| 16 | 100.701 | 6.8 | 1.59522 / 67.7 | element 9 |
| 17 | -49.684 | 1.6 | 1.78 / 35 | element 10 |
| 18 | 29.466 | 5.31 | air |  |
| 19 | infinity | 5.69 | air |  |
| 20 | -24.844 | 4.86 | 1.497 / 81.5 | element 11 |
| 21 | -17.684 | 1.5 | 1.738 / 32.3 | element 12 |
| 22 | -149.642 | 0.2 | air |  |
| 23 | 77.056 | 8.59 | 1.59522 / 67.7 | element 13 |
| 24 | -32.641 | 0.2 | air |  |
| 25 | -303.46 | 5.8 | 1.854 / 40.4 | element 14, asphere |
| 26 | -46.961 | 36.36 | air |  |
| 27 | infinity | 2 | 1.51633 / 64.1 | filter |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.27943E-06 | -3.21044E-09 | 5.02252E-12 | -1.14954E-14 | 7.17402E-18 |
| 25 | 0 | -6.79027E-06 | -2.37631E-09 | 1.50951E-12 | -2.46689E-14 | 3.17958E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.2 | mm | 0.137 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
