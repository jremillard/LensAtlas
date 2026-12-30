# Zoom lens, 7 elements, 5.42 to 10.3 mm, f/2.9 to 4.1

- lens: US6646815B2/example-1
- source: US6646815B2
- example: Example 1, tables 1 and 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.42 to 10.3
- f_number: 2.9 to 4.1
- half_field_deg: 32.4 to 17.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 5.42 to 10.3 mm at f/2.9 to 4.1, with a half field of 32.4 to 17.9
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
| 1 | 5.42 | 2.9 | 32.4 | 7.88 | 4.8479 | 1.1918 | 1.303944 |
| 2 | 7.7 | not given | not given | 4.365 | 7.654 | 1.4185 | 1.297853 |
| 3 | 10.3 | 4.1 | 17.9 | 1.9438 | 10.5478 | 2.1946 | 1.302116 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.176 | 1 | 1.816 / 46.6 | element 1 |
| 2 | 3.774 | 1.54 | air | asphere |
| 3 | 6.52 | 1.9 | 1.847 / 23.8 | element 2 |
| 4 | 14.47 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 5.912 | 1.7 | 1.806 / 40.9 | element 3, asphere |
| 7 | -103.932 | 0.2 | air |  |
| 8 | 8.372 | 1.1 | 1.773 / 49.6 | element 4 |
| 9 | -31.181 | 0.55 | 1.847 / 23.8 | element 5 |
| 10 | 3.956 | 0.95 | air |  |
| 11 | -60.314 | 1 | 1.816 / 46.6 | element 6 |
| 12 | -11.999 | d12 | air |  |
| 13 | 21.816 | 1.4 | 1.729 / 54.7 | element 7 |
| 14 | -21.83 | d14 | air |  |
| 15 | infinity | 0 | air |  |
| 16 | infinity | 2.7 | 1.516 / 64.1 | glass block |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.5993 | 2.4237E-03 | -2.8829E-05 | 1.5751E-06 | -3.4281E-08 | 0 |
| 6 | -0.447202 | -2.6399E-04 | -1.9644E-05 | -2.0705E-07 | 6.3162E-07 | -7.3177E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.42 | mm | 0.0217 | printed | Example 1, tables 1 and 2, in text.md |
| f_2 | focal length | position 2 | 7.7 | mm | 0.0308 | printed | Example 1, tables 1 and 2, in text.md |
| f_3 | focal length | position 3 | 10.3 | mm | 0.0412 | printed | Example 1, tables 1 and 2, in text.md |
| f_group1 | focal length of group 1 | surfaces 1 to 4 | -9.786 | mm | 0.029 | printed | below table 2 in text.md |
| f_group2 | focal length of group 2 | surfaces 6 to 12 | 9.093 | mm | 0.027 | printed | below table 2 in text.md |
| f_group3 | focal length of group 3 | surfaces 13 to 14 | 15.17 | mm | 0.046 | printed | below table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprints corrected:** the text prints the radius of surface 6 as "-03.932" and that of surface
  7 as 3.372. With -103.932 and 8.372 the second group has the printed focal length of 9.093 (2.47
  before) and the image is at the same place at both ends of the zoom range to 0.002. The space A of
  the middle position is printed as "65", with the front lost; 4.365 gives the printed focal length
  of 7.7 and the same image place.
- The place of the stop is not in the table. The text says that S is the aperture stop, and the
  space A is 0.5 mm shorter than the space between the lenses: only with 0.5 mm added do all three
  printed focal lengths come out and the image stay at one place. So A is taken as the distance to
  the stop, and the stop is 0.5 mm in front of the second group. The surface numbers here count the
  stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
