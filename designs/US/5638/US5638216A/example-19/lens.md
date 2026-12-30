# Zoom lens, 9 elements, 1 to 9.5 mm, f/1.8 to 2.1

- lens: US5638216A/example-19
- source: US5638216A
- example: Example 19 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.5
- f_number: 1.8 to 2.1
- half_field_deg: 32.6 to 3.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 9.5 mm at f/1.8 to 2.1, with a half field of 32.6 to 3.85
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 32.6 | 0.15 | 3.15 | 1.38 | 1.3 | 0.2976584 |
| 2 | 3.19 | not given | not given | 1.96 | 1.34 | 0.74 | 1.94 | 0.2981603 |
| 3 | 9.5 | 2.1 | 3.85 | 3.02 | 0.28 | 1.38 | 1.3 | 0.3044286 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.2029 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 4.4892 | 1.48 | 1.60311 / 60.7 | element 2 |
| 3 | -43.4681 | 0.04 | air |  |
| 4 | 3.5123 | 0.72 | 1.6968 / 55.5 | element 3 |
| 5 | 8.668 | d5 | air |  |
| 6 | 7.0409 | 0.1 | 1.883 / 40.8 | element 4 |
| 7 | 1.2364 | 0.5417 | air |  |
| 8 | -1.9027 | 0.1 | 1.6968 / 55.5 | element 5 |
| 9 | 2.2563 | 0.22 | air |  |
| 10 | 3.0019 | 0.32 | 1.84666 / 23.8 | element 6 |
| 11 | -34.088 | d11 | air |  |
| 12 | infinity | 0.22 | air | stop |
| 13 | 3.0542 | 0.52 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -6.0637 | d14 | air |  |
| 15 | 2.9936 | 0.1 | 1.84666 / 23.8 | element 8 |
| 16 | 1.3464 | 0.84 | 1.58313 / 59.4 | element 9 |
| 17 | -3.2823 | d17 | air | asphere |
| 18 | infinity | 1.06 | 1.51633 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0.71419 | -1.8713E-02 | -6.2148E-05 | -5.906E-04 | -5.2016E-04 |
| 17 | -2.2656 | -1.1298E-03 | -1.4836E-03 | -2.8468E-03 | -7.517E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 19 in text.md |
| f_2 | focal length | position 2 | 3.19 | mm | 0.0128 | printed | Example 19 in text.md |
| f_3 | focal length | position 3 | 9.5 | mm | 0.038 | printed | Example 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0018 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
