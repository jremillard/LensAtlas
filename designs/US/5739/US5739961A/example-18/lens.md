# Zoom lens, 10 elements, 1 to 10.06 mm, f/1.85 to 2.24

- lens: US5739961A/example-18
- source: US5739961A
- example: Example 18 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10.06
- f_number: 1.85 to 2.24
- half_field_deg: 32.1 to 3.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 1 to 10.06 mm at f/1.85 to 2.24, with a half field of 32.1 to 3.55
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 32.1 | 0.17 | 3.32 | 1.23 | 1.018715 |
| 2 | 4.71 | not given | not given | 2.61 | 0.48 | 0.49 | 2.160338 |
| 3 | 10.06 | 2.24 | 3.55 | 3.65 | 0.2 | 1.06 | 0.8429133 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.619 | 0.251 | 1.84666 / 23.8 | element 1 |
| 2 | 5.474 | 0.188 | air |  |
| 3 | 6.931 | 0.817 | 1.6968 / 55.5 | element 2 |
| 4 | -36.423 | 0.041 | air |  |
| 5 | 3.968 | 0.817 | 1.6968 / 55.5 | element 3 |
| 6 | 17.959 | d6 | air |  |
| 7 | 13.159 | 0.167 | 1.7725 / 49.6 | element 4 |
| 8 | 1.137 | 0.565 | air | asphere |
| 9 | -2.685 | 0.146 | 1.72 / 50.3 | element 5 |
| 10 | 2.296 | 0.209 | air |  |
| 11 | 2.754 | 0.461 | 1.84666 / 23.8 | element 6 |
| 12 | -36.821 | d12 | air |  |
| 13 | infinity | 0.314 | air | stop |
| 14 | 12.078 | 0.628 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -2.911 | d15 | air |  |
| 16 | 9.271 | 0.167 | 1.84666 / 23.8 | element 8 |
| 17 | 2.285 | 0.712 | 1.51633 / 64.2 | element 9 |
| 18 | -3.873 | 0.209 | air |  |
| 19 | -22.913 | 0.502 | 1.48749 / 70.2 | element 10 |
| 20 | -2.822 | 1.047 | air |  |
| 21 | infinity | 1.047 | 1.51633 / 64.2 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.07283 | -1.913E-02 | -1.473E-03 | -1.149E-06 | 3.072E-06 |
| 14 | 8.4e-09 | -1.997E-02 | -5.556E-04 | -1.398E-04 | -2.077E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 18 in text.md |
| f_2 | focal length | position 2 | 4.71 | mm | 0.0188 | printed | Example 18 in text.md |
| f_3 | focal length | position 3 | 10.06 | mm | 0.0402 | printed | Example 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to the focal length 1 at the wide end.
- Published a second time with the same numbers in US5754346A.
- Misprint: the text prints the index 1.54633 for surface 17. The twin patent US5754346A prints the
  same example with 1.51633. With it the three focal lengths follow.
- The exponents of the aspheric terms are taken from the twin patent US5754346A, where the text has
  them complete (K of surface 8 is 7.283E-2, K of surface 14 is 8.397E-9).
- The table was read by an AI from the text of the patent and traced before it was taken.
