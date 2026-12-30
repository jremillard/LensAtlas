# Video zoom lens with plastic lenses, 9 elements, 10 to 60 mm, f/2.1 to f/2.8

- lens: US5671062A/example-1
- source: US5671062A
- example: Example 1 in text.md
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

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.1 | 23.2 | 0.43 | 24 | 7.73 | 10.63 | 0.01600762 |
| 2 | 30.3 | not given | not given | 14.83 | 9.59 | 4.42 | 13.94 | 0.01936329 |
| 3 | 60 | 2.8 | 4.1 | 20.95 | 3.48 | 8.16 | 10.2 | 0.03903271 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.42 | 1.71 | 1.805 / 25.5 | element 1 |
| 2 | 17.95 | 6.86 | 1.589 / 61.3 | element 2 |
| 3 | -151.99 | d3 | air | asphere |
| 4 | 21.02 | 1.14 | 1.834 / 37.2 | element 3 |
| 5 | 9.27 | 3.92 | air |  |
| 6 | -12.32 | 1.14 | 1.697 / 48.5 | element 4 |
| 7 | 11.69 | 3.29 | 1.847 / 23.8 | element 5 |
| 8 | infinity | d8 | air |  |
| 9 | infinity | 0.57 | air | stop |
| 10 | 15.08 | 4.29 | 1.589 / 61.3 | element 6, asphere |
| 11 | -21.86 | 4.01 | air | asphere |
| 12 | -24.16 | 1.14 | 1.847 / 23.8 | element 7 |
| 13 | 83.03 | d13 | air |  |
| 14 | 20.59 | 1.14 | 1.586 / 31 | element 8, asphere |
| 15 | 11.41 | 1.82 | air |  |
| 16 | 13.6 | 6.43 | 1.492 / 57 | element 9, asphere |
| 17 | -13.41 | d17 | air | asphere |
| 18 | infinity | 8.29 | 1.517 / 64.2 | plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.67E-06 | -3.85E-09 | -9.66E-12 | 3.01E-14 |
| 10 | 0 | -1.06E-05 | -2.85E-07 | -1.96E-10 | 1.44E-10 |
| 11 | 0 | 6.56E-05 | -1.43E-07 | -3.97E-10 | 1.44E-10 |
| 14 | 0 | -3.9E-05 | 0 | 0 | 0 |
| 16 | 0 | -4.38E-05 | 0 | 0 | 0 |
| 17 | 0 | 4.57E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 30.3 | mm | 0.121 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image falls on the back of the last glass plate, within 0.1 mm in all three settings.
- The patent prints F-number 2.1 to 2.8 and half field 23.2 to 4.1 degrees for all six examples,
  without values for the middle setting.
- The last group is a pair of a negative and a positive lens, at least one of plastic, chosen so
  that heat does not change its focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
