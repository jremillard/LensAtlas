# Video zoom lens with plastic lenses, 9 elements, 10 to 60 mm, f/2.1 to f/2.8

- lens: US5671062A/example-3
- source: US5671062A
- example: Example 3 in text.md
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
| 1 | 10 | 2.1 | 23.2 | 0.91 | 23.39 | 8.88 | 9.93 | 0.038291 |
| 2 | 30.3 | not given | not given | 15.98 | 8.32 | 5.32 | 13.49 | 0.06040421 |
| 3 | 60 | 2.8 | 4.1 | 23.45 | 0.86 | 9.17 | 9.64 | 0.09192412 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.61 | 1.71 | 1.805 / 25.5 | element 1 |
| 2 | 19.45 | 6.86 | 1.589 / 61.3 | element 2 |
| 3 | -153.09 | d3 | air | asphere |
| 4 | 33.16 | 1.14 | 1.834 / 37.2 | element 3 |
| 5 | 10.68 | 3.92 | air |  |
| 6 | -13.1 | 1.14 | 1.697 / 48.5 | element 4 |
| 7 | 14.09 | 3.29 | 1.847 / 23.8 | element 5 |
| 8 | -106.24 | d8 | air |  |
| 9 | infinity | 0.57 | air | stop |
| 10 | 14.31 | 4.29 | 1.589 / 61.3 | element 6, asphere |
| 11 | -26.27 | 5.35 | air | asphere |
| 12 | -23.19 | 1.14 | 1.847 / 23.8 | element 7 |
| 13 | 35.08 | d13 | air |  |
| 14 | 13.56 | 1.14 | 1.689 / 31.1 | element 8, asphere |
| 15 | 10.51 | 0.14 | air |  |
| 16 | 10.35 | 6.43 | 1.492 / 57 | element 9, asphere |
| 17 | -15.26 | d17 | air | asphere |
| 18 | infinity | 8.29 | 1.517 / 64.2 | plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.46E-06 | -4.04E-09 | 4.99E-12 | -9.2E-15 |
| 10 | 0 | -1.14E-05 | -3.19E-07 | 4.4E-09 | 2.38E-10 |
| 11 | 0 | 6.03E-05 | -1.47E-07 | 2.22E-09 | 3.17E-10 |
| 14 | 0 | -8.74E-06 | 0 | 0 | 0 |
| 16 | 0 | -6.97E-05 | 0 | 0 | 0 |
| 17 | 0 | 1.06E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 30.3 | mm | 0.121 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two misprints are corrected. The index of the lens at surface 6 is printed as 1.691, used 1.697,
  as in the other examples and as its Abbe number 48.5 wants. The A4 of surface 17 is printed as
  0.106 x 10^-4, used 1.06 x 10^-4; with it the light on the axis is sharp, as printed the edge ray
  misses by 0.8 mm.
- The image falls on the back of the last glass plate, within 0.1 mm in all three settings.
- The patent prints F-number 2.1 to 2.8 and half field 23.2 to 4.1 degrees for all six examples,
  without values for the middle setting.
- The last group is a pair of a negative and a positive lens, at least one of plastic, chosen so
  that heat does not change its focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
