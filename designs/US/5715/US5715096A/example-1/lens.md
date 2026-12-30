# Zoom lens, 5 elements, 29 to 96.5 mm, f/6 to 8.5

- lens: US5715096A/example-1
- source: US5715096A
- example: Example 1 in text.md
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
| 1 | 29 | 6 | not given | 2.8 | 13.231 | 6.217 |
| 2 | 69.5 | 7.5 | not given | 12.789 | 4.098 | 36.503 |
| 3 | 96.5 | 8.5 | not given | 16.328 | 1.861 | 54.7211 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.41 | 3.8 | 1.623 / 60.56 | element 1, asphere |
| 2 | -29.856 | 1.03 | 1.748 / 45 | element 2 |
| 3 | 25.5482 | 2 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | -9.006 | 1.362 | 1.748 / 45 | element 3 |
| 6 | -14.182 | 0.2 | air | asphere |
| 7 | 65.773 | 4.37 | 1.591 / 61.5 | element 4 |
| 8 | -10.764 | d8 | air | asphere |
| 9 | -12.148 | 1.242 | 1.554 / 63.7 | element 5, asphere |
| 10 | 250 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.3075E-06 | 1.2933E-07 | -2.1329E-09 | 2.1798E-11 | 0 | 0 | 0 | 0 |
| 6 | 0 | 4.5598E-05 | -4.446E-07 | 1.2017E-08 | -1.5272E-10 | 0 | 0 | 0 | 0 |
| 8 | 0 | 8.0663E-05 | 1.0308E-06 | -6.5724E-09 | 9.2429E-11 | 0 | 0 | 0 | 0 |
| 9 | -1.54974 | 0 | 3.522E-07 | -3.6546E-09 | -4.1734E-11 | 1.3967E-12 | -1.7409E-14 | 7.9515E-17 | -3.6689E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.217 | mm | 0.174 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 69.5 | mm | 0.278 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 36.503 | mm | 0.417 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 96.5 | mm | 0.386 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 54.7211 | mm | 0.579 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
