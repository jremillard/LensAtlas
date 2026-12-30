# Video zoom lens with plastic lenses, 9 elements, 10 to 60 mm, f/2.1 to f/2.8

- lens: US5671062A/example-6
- source: US5671062A
- example: Example 6 in text.md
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
| 1 | 10 | 2.1 | 23.2 | 1.62 | 22.14 | 8.28 | 10.91 | 0.02335637 |
| 2 | 30.3 | not given | not given | 16.04 | 7.72 | 4.27 | 14.92 | 0.02307284 |
| 3 | 60 | 2.8 | 4.1 | 23.33 | 0.43 | 7.57 | 11.62 | 0.03048425 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.01 | 1.71 | 1.805 / 25.5 | element 1 |
| 2 | 18.92 | 6.86 | 1.589 / 61.3 | element 2 |
| 3 | -158.3 | d3 | air | asphere |
| 4 | 34.09 | 1.14 | 1.834 / 37.2 | element 3 |
| 5 | 10.35 | 3.92 | air |  |
| 6 | -12.32 | 1.14 | 1.697 / 48.5 | element 4 |
| 7 | 13.92 | 3.29 | 1.847 / 23.8 | element 5 |
| 8 | -89.72 | d8 | air |  |
| 9 | infinity | 0.57 | air | stop |
| 10 | 16.78 | 4.29 | 1.589 / 61.3 | element 6, asphere |
| 11 | -27.46 | 5.66 | air | asphere |
| 12 | -19.43 | 1.14 | 1.847 / 23.8 | element 7 |
| 13 | 642.89 | d13 | air |  |
| 14 | 13.95 | 1.14 | 1.689 / 31.1 | element 8, asphere |
| 15 | 9.32 | 6.43 | 1.492 / 57 | element 9, asphere |
| 16 | -15.55 | d16 | air | asphere |
| 17 | infinity | 8.29 | 1.517 / 64.2 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.41E-06 | -2.2E-09 | -9.25E-12 | 2.29E-14 |
| 10 | 0 | 9.9E-06 | -2.61E-07 | 5.32E-09 | 1.92E-10 |
| 11 | 0 | 5.47E-05 | -6.56E-08 | 3.36E-10 | 2.95E-10 |
| 14 | 0 | -4.69E-05 | -1.33E-07 | -2.07E-09 | 9.18E-11 |
| 15 | 0 | -6.27E-05 | -1.64E-06 | -9.43E-09 | 2.24E-10 |
| 16 | 0 | 1E-04 | 2.16E-07 | -2.55E-09 | 6.92E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 30.3 | mm | 0.121 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two misprints are corrected. The radius of surface 11 is printed as -23.46, used -27.46: then the
  focal lengths follow at all three settings and the image stays on the back of the plate; as
  printed it is 2 mm away. The index of the lens at surface 12 is printed as 1.841, used 1.847, as
  in the other examples and as its Abbe number 23.8 wants.
- The image falls on the back of the last glass plate, within 0.1 mm in all three settings.
- The patent prints F-number 2.1 to 2.8 and half field 23.2 to 4.1 degrees for all six examples,
  without values for the middle setting.
- The last group is a pair of a negative and a positive lens, at least one of plastic, chosen so
  that heat does not change its focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
