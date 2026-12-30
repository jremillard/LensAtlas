# Zoom lens, 10 elements, 1 to 7.6 mm, f/2.25 to 3.15

- lens: US5247393A/example-4
- source: US5247393A
- example: Example 4 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 2.25 to 3.15
- half_field_deg: 24.3 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 1 to 7.6 mm at f/2.25 to 3.15, with a half field of 24.3 to 3.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.25 | 24.3 | 0.11 | 1.59 | 0.48 | 0.7916888 |
| 2 | 4.3 | not given | not given | 1.94 | 0.66 | 0.34 | 1.179033 |
| 3 | 7.6 | 3.15 | 3.4 | 2.42 | 0.14 | 0.2 | 0.8065353 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.2247 | 0.1389 | 1.80518 / 25.4 | element 1 |
| 2 | 3.7417 | 0.5278 | 1.49171 / 57.4 | element 2 |
| 3 | -4.4861 | 0.0278 | air |  |
| 4 | 2.2375 | 0.4028 | 1.49171 / 57.4 | element 3, asphere |
| 5 | 8.6842 | d5 | air |  |
| 6 | 1.7523 | 0.0694 | 1.834 / 37.2 | element 4 |
| 7 | 1.0309 | 0.2911 | air |  |
| 8 | -1.3059 | 0.0694 | 1.7725 / 49.6 | element 5 |
| 9 | 0.6634 | 0.2917 | 1.84666 / 23.9 | element 6 |
| 10 | 2.8447 | d10 | air |  |
| 11 | infinity | d11 | air |  |
| 12 | 1.1433 | 0.6667 | 1.49171 / 57.4 | element 7, asphere |
| 13 | -0.8594 | 0.0694 | 1.84666 / 23.9 | element 8 |
| 14 | -1.4786 | 1.2084 | air |  |
| 15 | 0.8386 | 0.4243 | 1.49171 / 57.4 | element 9 |
| 16 | 1.3467 | 0.2091 | air | asphere |
| 17 | -0.9075 | 0.0694 | 1.84666 / 23.9 | element 10 |
| 18 | -1.3215 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -1.97151E-03 | -3.08107E-04 | -1.72207E-04 |
| 12 | 0 | -5.09175E-02 | -9.03499E-02 | 2.23981E-01 |
| 16 | 0 | 2.65684E-01 | 3.58555E-01 | 2.07345E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 4.3 | mm | 0.0172 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.0304 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric coefficients B, C, D are taken for r^4, r^6 and r^8 (A = 0 and E = 0). The rays come
  together with this reading.
- The table was read by an AI from the text of the patent and traced before it was taken.
