# Zoom lens, 7 elements, 8.25 to 23.35 mm, f/2.88 to 5.05

- lens: US6646815B2/example-5
- source: US6646815B2
- example: Example 5, tables 9 and 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.25 to 23.35
- f_number: 2.88 to 5.05
- half_field_deg: 29.5 to 10.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces. The focal length is 8.25 to 23.35 mm at f/2.88 to 5.05, with a half field of 29.5 to 10.7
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

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 8.25 | 2.88 | 29.5 | 17.441 | 7.377 | 2.23 | 1.979242 |
| 2 | 13.88 | not given | not given | 7.55 | 13.255 | 2.504 | 1.972212 |
| 3 | 23.35 | 5.05 | 10.7 | 1.9 | 23.8 | 2.475 | 1.946714 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.787 | 1 | 1.816 / 46.6 | element 1 |
| 2 | 7.462 | 2.41 | air | asphere |
| 3 | 12.249 | 1.76 | 1.847 / 23.8 | element 2 |
| 4 | 27.84 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 8.059 | 1.8 | 1.806 / 40.9 | element 3, asphere |
| 7 | 1609.948 | 0.2 | air |  |
| 8 | 15.173 | 1.49 | 1.773 / 49.6 | element 4 |
| 9 | -42.814 | 1.29 | 1.805 / 25.4 | element 5 |
| 10 | 5.607 | 1.38 | air |  |
| 11 | 44.681 | 1.17 | 1.729 / 46.6 | element 6 |
| 12 | -44.701 | d12 | air |  |
| 13 | 32.271 | 1.8 | 1.697 / 55.5 | element 7 |
| 14 | -38.5 | d14 | air | asphere |
| 15 | infinity | 2.97 | 1.516 / 64.1 | glass block |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.01053 | 7.0921E-04 | -8.2927E-06 | 1.1566E-07 | -7.9377E-10 |
| 6 | -1.79802 | 2.5005E-04 | -1.0578E-06 | 1.9996E-08 | -9.496E-10 |
| 14 | 0 | 1.1572E-04 | -5.3451E-06 | 1.7214E-07 | -2.204E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.25 | mm | 0.033 | printed | Example 5, tables 9 and 10, in text.md |
| f_2 | focal length | position 2 | 13.88 | mm | 0.0555 | printed | Example 5, tables 9 and 10, in text.md |
| f_3 | focal length | position 3 | 23.35 | mm | 0.0934 | printed | Example 5, tables 9 and 10, in text.md |
| f_group1 | focal length of group 1 | surfaces 1 to 4 | -18.26 | mm | 0.055 | printed | below table 10 in text.md |
| f_group2 | focal length of group 2 | surfaces 6 to 12 | 14.686 | mm | 0.044 | printed | below table 10 in text.md |
| f_group3 | focal length of group 3 | surfaces 13 to 14 | 25.46 | mm | 0.076 | printed | below table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** the table prints a term A_12 = -4.0463e-08 for surface 5, the same number
  as in examples 3 and 4. It is left out here: with it the edge rays miss the axis by more than 4
  mm, without it by less than 0.03 mm.
- The place of the stop is not in the table. The text says that S is the aperture stop, and the
  space A is 0.5 mm shorter than the space between the lenses: only with 0.5 mm added do all three
  printed focal lengths come out and the image stay at one place. So A is taken as the distance to
  the stop, and the stop is 0.5 mm in front of the second group. The surface numbers here count the
  stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
