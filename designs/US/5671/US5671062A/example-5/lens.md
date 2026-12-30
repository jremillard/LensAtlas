# Video zoom lens with plastic lenses, 9 elements, 10 to 60 mm, f/2.1 to f/2.8

- lens: US5671062A/example-5
- source: US5671062A
- example: Example 5 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 60
- f_number: 2.1 to 2.8
- half_field_deg: 23.2 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Sony Corporation from the patent "Zoom lens having a light weight and temperature
independent fourth lens group". It has 9 elements and 5 aspheric surfaces. The focal length is 10 to
60 mm at f/2.1 to 2.8, with a half field of 23.2 to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.1 | 23.2 | 1.38 | 23.24 | 8.43 | 10.17 | 0.02789673 |
| 2 | 30.3 | not given | not given | 16.79 | 7.84 | 5.04 | 13.57 | 0.02361621 |
| 3 | 60 | 2.8 | 4.1 | 24.2 | 0.43 | 8.62 | 9.98 | 0.05538502 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.55 | 1.71 | 1.805 / 25.5 | element 1 |
| 2 | 19.33 | 6.86 | 1.589 / 61.3 | element 2 |
| 3 | -168.61 | d3 | air | asphere |
| 4 | 46.68 | 1.14 | 1.834 / 37.2 | element 3 |
| 5 | 11.2 | 3.92 | air |  |
| 6 | -13.16 | 1.14 | 1.697 / 48.5 | element 4 |
| 7 | 15.5 | 3.29 | 1.847 / 23.8 | element 5 |
| 8 | -68.4 | d8 | air |  |
| 9 | infinity | 0.57 | air | stop |
| 10 | 16.28 | 4.29 | 1.589 / 61.3 | element 6, asphere |
| 11 | -34.23 | 5.38 | air | asphere |
| 12 | -41.79 | 1.14 | 1.847 / 23.8 | element 7 |
| 13 | 47.63 | d13 | air |  |
| 14 | 18.43 | 1.14 | 1.586 / 31 | element 8, asphere |
| 15 | 10.3 | 6.43 | 1.589 / 61.3 | element 9 |
| 16 | -23.21 | d16 | air | asphere |
| 17 | infinity | 8.29 | 1.517 / 64.2 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.98E-06 | -1.46E-09 | -1.13E-11 | 2.83E-14 |
| 10 | 0 | 9.15E-06 | -2.29E-07 | 7.24E-09 | 1.85E-10 |
| 11 | 0 | 6.49E-05 | -5.89E-08 | 1.92E-09 | 3.25E-10 |
| 14 | 0 | -2.12E-05 | 5.24E-08 | -2.58E-09 | 7.32E-11 |
| 16 | 0 | 6.8E-05 | -1.04E-08 | -2.3E-09 | 8.6E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 30.3 | mm | 0.121 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text has lost the first digit of seven radii. Printed: r1 7.55, r2 9.33, r4 6.68, r5 1.20, r7
  5.50, r13 7.63, r15 0.30. Used here: 27.55, 19.33, 46.68, 11.20, 15.50, 47.63 and 10.30. All
  combinations of digits were tried. Only this one gives the printed focal lengths 10.0, 30.3 and
  60.0 mm and keeps the image at one place. r15 is the least certain, as it lies between two
  materials of nearly the same index: 20.30 is only slightly worse.
- The image falls on the back of the last glass plate, within 0.1 mm in all three settings.
- The patent prints F-number 2.1 to 2.8 and half field 23.2 to 4.1 degrees for all six examples,
  without values for the middle setting.
- The last group is a pair of a negative and a positive lens, at least one of plastic, chosen so
  that heat does not change its focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
