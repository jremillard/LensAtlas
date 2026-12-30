# Zoom lens, 8 elements, 5.42 to 10.3 mm, f/2.9 to 3.85

- lens: US6646815B2/example-6
- source: US6646815B2
- example: Example 6, tables 11 and 12, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.42 to 10.3
- f_number: 2.9 to 3.85
- half_field_deg: 32.4 to 18.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 8 elements and 2 aspheric
surfaces. The focal length is 5.42 to 10.3 mm at f/2.9 to 3.85, with a half field of 32.4 to 18.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.42 | 2.9 | 32.4 | 11.583 | 2.798 | 1.1918 | 1.298873 |
| 2 | 7.47 | not given | not given | 6.5829 | 4.8643 | 1.3266 | 1.297254 |
| 3 | 10.3 | 3.85 | 18.3 | 1.9438 | 6.9381 | 2.1946 | 1.293909 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.278 | 1 | 1.883 / 40.8 | element 1 |
| 2 | 9.336 | 1.96 | air |  |
| 3 | -396.301 | 0.6 | 1.516 / 64.1 | element 2 |
| 4 | 7.975 | 1.6 | 1.847 / 23.8 | element 3 |
| 5 | 15.834 | d5 | air |  |
| 6 | infinity | 0.5 | air | stop |
| 7 | 5.137 | 1.22 | 1.806 / 40.9 | element 4, asphere |
| 8 | -22.737 | 0.2 | air | asphere |
| 9 | 10.276 | 1.1 | 1.773 / 49.6 | element 5 |
| 10 | -32.327 | 0.8 | 1.847 / 23.8 | element 6 |
| 11 | 3.166 | 0.95 | air |  |
| 12 | -4.736 | 1 | 1.816 / 46.6 | element 7 |
| 13 | -4.48 | d13 | air |  |
| 14 | 33.559 | 1.5 | 1.729 / 54.7 | element 8 |
| 15 | -9.983 | d15 | air |  |
| 16 | infinity | 2.7 | 1.516 / 64.1 | glass block |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -2.812 | 7.3961E-04 | 6.3091E-04 | -4.1788E-04 | 6.9553E-05 |
| 8 | -2.812 | 7.3961E-04 | 6.3091E-04 | -4.1788E-04 | 6.9553E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.42 | mm | 0.0217 | printed | Example 6, tables 11 and 12, in text.md |
| f_2 | focal length | position 2 | 7.47 | mm | 0.0299 | printed | Example 6, tables 11 and 12, in text.md |
| f_3 | focal length | position 3 | 10.3 | mm | 0.0412 | printed | Example 6, tables 11 and 12, in text.md |
| f_group1 | focal length of group 1 | surfaces 1 to 5 | -15.714 | mm | 0.047 | printed | below table 12 in text.md |
| f_group2 | focal length of group 2 | surfaces 7 to 13 | 10.235 | mm | 0.031 | printed | below table 12 in text.md |
| f_group3 | focal length of group 3 | surfaces 14 to 15 | 10.708 | mm | 0.032 | printed | below table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** the thickness of surface 13 is printed as 0.500. With 1.500 the third
  group has the printed focal length of 10.708 (10.61 before), the three focal lengths come out and
  the image stays at the same place to 0.006.
- **Doubtful values:** aspheric terms. The table prints the same terms for the sixth and the seventh
  surface.
- The place of the stop is not in the table. The text says that S is the aperture stop, and the
  space A is 0.5 mm shorter than the space between the lenses: only with 0.5 mm added do all three
  printed focal lengths come out and the image stay at one place. So A is taken as the distance to
  the stop, and the stop is 0.5 mm in front of the second group. The surface numbers here count the
  stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
