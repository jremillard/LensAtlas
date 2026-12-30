# Zoom lens, 5 elements, 29 to 96.5 mm, f/6 to 8.5

- lens: US5715096A/example-2
- source: US5715096A
- example: Example 2 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 96.5
- f_number: 6 to 8.5
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens". It has 5 elements and 4 aspheric
surfaces. The focal length is 29 to 96.5 mm at f/6 to 8.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 29 | 6 | not given | 2.6 | 12.63 | 6.138 |
| 2 | 69.5 | 7.5 | not given | 9.742 | 3.854 | 37.637 |
| 3 | 96.5 | 8.5 | not given | 11.926 | 1.864 | 57.465 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.338 | 3.8 | 1.623 / 60.56 | element 1, asphere |
| 2 | -20.287 | 1.03 | 1.792 / 47.7 | element 2 |
| 3 | 31.066 | 2.45 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | -7.303 | 1.5 | 1.569 / 36.1 | element 3 |
| 6 | -10.175 | 0.19 | air | asphere |
| 7 | 33.384 | 5.01 | 1.51 / 61.43 | element 4 |
| 8 | -12.075 | d8 | air | asphere |
| 9 | -12.186 | 1.242 | 1.554 / 63.7 | element 5, asphere |
| 10 | 129.406 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.5745E-05 | 6.0466E-07 | -3.0485E-08 | 1.0428E-09 | -1.1087E-11 | -1.7958E-13 | 5.738E-15 | -4.2055E-17 |
| 6 | 0 | -8.6076E-05 | 4.7961E-06 | -8.3786E-07 | 5.7272E-08 | -2.2859E-09 | 5.2964E-11 | -6.6299E-13 | 3.4526E-15 |
| 8 | 0 | 2E-04 | -4.802E-06 | 4.2657E-07 | -1.6892E-08 | 3.5594E-10 | -3.6112E-12 | 9.0546E-15 | 6.626E-17 |
| 9 | -1.786022 | 0 | -1.3178E-06 | 8.5244E-08 | -2.373E-09 | 3.3288E-11 | -2.2401E-13 | 4.6121E-16 | 9.7368E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.138 | mm | 0.174 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 69.5 | mm | 0.278 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 37.637 | mm | 0.417 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 96.5 | mm | 0.386 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.465 | mm | 0.579 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 3.20 for the thickness of the first lens. With 3.80, as in examples 1 and 3, the
  three printed focal lengths follow within 0.3 percent and the image distances too; with 3.20 the
  focal lengths come out as 29.4, 72.7 and 103.1.
- The table was read by an AI from the text of the patent and traced before it was taken.
