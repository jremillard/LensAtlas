# Video zoom lens with plastic lenses, 9 elements, 10 to 60 mm, f/2.1 to f/2.8

- lens: US5671062A/example-4
- source: US5671062A
- example: Example 4 in text.md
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
independent fourth lens group". It has 9 elements and 6 aspheric surfaces. The focal length is 10 to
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
| 1 | 10 | 2.1 | 23.2 | 1.89 | 22.74 | 8.86 | 10.02 | 0.01891534 |
| 2 | 30.3 | not given | not given | 16.64 | 7.99 | 4.95 | 13.93 | 0.01065464 |
| 3 | 60 | 2.8 | 4.1 | 23.92 | 0.71 | 8.15 | 10.74 | 0.01941538 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.48 | 1.71 | 1.805 / 25.5 | element 1 |
| 2 | 19.24 | 6.86 | 1.589 / 61.3 | element 2 |
| 3 | -156.54 | d3 | air | asphere |
| 4 | 38.88 | 1.14 | 1.834 / 37.2 | element 3 |
| 5 | 10.5 | 3.92 | air |  |
| 6 | -12.5 | 1.14 | 1.697 / 48.5 | element 4 |
| 7 | 14.37 | 3.29 | 1.847 / 23.8 | element 5 |
| 8 | -73.9 | d8 | air |  |
| 9 | infinity | 0.57 | air | stop |
| 10 | 15.38 | 4.29 | 1.589 / 61.3 | element 6, asphere |
| 11 | -26.47 | 5.09 | air | asphere |
| 12 | -30.71 | 1.14 | 1.847 / 23.8 | element 7 |
| 13 | 38.64 | d13 | air |  |
| 14 | 14.07 | 1.14 | 1.586 / 31 | element 8, asphere |
| 15 | 9.37 | 6.43 | 1.492 / 57 | element 9, asphere |
| 16 | -17.11 | d16 | air | asphere |
| 17 | infinity | 8.29 | 1.517 / 64.2 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.42E-06 | -2.1E-09 | -6.99E-12 | 1.6E-14 |
| 10 | 0 | -1.01E-05 | -2.95E-07 | 2.46E-09 | 2.03E-10 |
| 11 | 0 | 5.85E-05 | -2.12E-07 | 8.33E-10 | 2.65E-10 |
| 14 | 0 | -3.97E-05 | -9.3E-08 | -1.02E-09 | 7.1E-11 |
| 15 | 0 | -4.61E-05 | -1.18E-06 | -6.23E-09 | -7.11E-11 |
| 16 | 0 | 1.07E-04 | -5.47E-08 | 2.01E-10 | 1.12E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 30.3 | mm | 0.121 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image falls on the back of the last glass plate, within 0.1 mm in all three settings.
- The patent prints F-number 2.1 to 2.8 and half field 23.2 to 4.1 degrees for all six examples,
  without values for the middle setting.
- The last group is a pair of a negative and a positive lens, at least one of plastic, chosen so
  that heat does not change its focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
