# Zoom lens, 7 elements, 5.42 to 10.3 mm, f/2.9 to 4.1

- lens: US6646815B2/example-3
- source: US6646815B2
- example: Example 3, tables 5 and 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.42 to 10.3
- f_number: 2.9 to 4.1
- half_field_deg: 32.3 to 17.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces. The focal length is 5.42 to 10.3 mm at f/2.9 to 4.1, with a half field of 32.3 to 17.9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.42 | 2.9 | 32.3 | 7.3643 | 4.8374 | 1.1918 | 1.2969 |
| 2 | 7.58 | not given | not given | 4.2849 | 7.6904 | 1.3944 | 1.292861 |
| 3 | 10.3 | 4.1 | 17.9 | 1.9438 | 11.0319 | 2.1946 | 1.285483 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.975 | 1 | 1.816 / 46.6 | element 1 |
| 2 | 3.672 | 1.62 | air | asphere |
| 3 | 6.828 | 1.9 | 1.847 / 23.8 | element 2 |
| 4 | 16.818 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 5.902 | 1.7 | 1.806 / 40.9 | element 3, asphere |
| 7 | -71.749 | 0.2 | air |  |
| 8 | 8.089 | 1.1 | 1.773 / 49.6 | element 4 |
| 9 | -45.688 | 0.55 | 1.847 / 23.8 | element 5 |
| 10 | 4.012 | 0.95 | air |  |
| 11 | -88.578 | 1 | 1.497 / 56 | element 6 |
| 12 | -10.502 | d12 | air | asphere |
| 13 | 19.739 | 1.4 | 1.729 / 54.7 | element 7 |
| 14 | -23.587 | d14 | air |  |
| 15 | infinity | 0 | air |  |
| 16 | infinity | 2.7 | 1.51633 / 64.1 | glass block |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.5583 | 2.3449E-03 | -3.5245E-05 | 1.9043E-06 | -5.1163E-08 | 0 |
| 6 | -0.59452 | -1.893E-04 | -9.99179E-06 | -9.3086E-07 | 4.5648E-07 | -4.0463E-08 |
| 12 | -3.1516 | 9.955E-05 | 1.505E-04 | -4.9337E-05 | 7.2685E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.42 | mm | 0.0217 | printed | Example 3, tables 5 and 6, in text.md |
| f_2 | focal length | position 2 | 7.58 | mm | 0.0303 | printed | Example 3, tables 5 and 6, in text.md |
| f_3 | focal length | position 3 | 10.3 | mm | 0.0412 | printed | Example 3, tables 5 and 6, in text.md |
| f_group1 | focal length of group 1 | surfaces 1 to 4 | -9.148 | mm | 0.027 | printed | below table 6 in text.md |
| f_group2 | focal length of group 2 | surfaces 6 to 12 | 8.942 | mm | 0.027 | printed | below table 6 in text.md |
| f_group3 | focal length of group 3 | surfaces 13 to 14 | 14.941 | mm | 0.045 | printed | below table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the stop is not in the table. The text says that S is the aperture stop, and the
  space A is 0.5 mm shorter than the space between the lenses: only with 0.5 mm added do all three
  printed focal lengths come out and the image stay at one place. So A is taken as the distance to
  the stop, and the stop is 0.5 mm in front of the second group. The surface numbers here count the
  stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
