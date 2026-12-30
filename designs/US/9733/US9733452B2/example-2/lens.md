# Miniature camera lens, 3 elements, 1.24 mm, f/2

- lens: US9733452B2/example-2
- source: US9733452B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.24
- f_number: 2
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens system with a
wide field of view". It has 3 elements and 6 aspheric surfaces. The focal length is 1.24 mm at f/2,
with a half field of 23.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 2.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 23.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | -0.025 | air | stop |
| 3 | 0.886 | 0.331 | 1.544 / 56.000 | element 1, asphere |
| 4 | -1.466 | 0.121 | air | asphere |
| 5 | -0.421 | 0.192 | 1.651 / 21.500 | element 2, asphere |
| 6 | -0.694 | 0.163 | air | asphere |
| 7 | 0.477 | 0.251 | 1.535 / 56.000 | element 3, asphere |
| 8 | 0.547 | 0.34 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.167 | filter or cover glass |
| 10 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -1.9566 | -5.4445E-01 | 1.2215E+00 | -7.7254E+00 | -6.2292E+02 | -1.5113E+04 | 1.4333E+05 |
| 4 | 11.982 | -2.8218E+00 | -2.2349E+00 | 2.1695E+01 | 2.5877E+02 | 1.7908E+03 | -4.8661E+03 |
| 5 | -0.25128 | -4.259E+00 | 5.6898E+01 | 6.5023E+01 | 3.6131E+02 | -1.1856E+04 | 4.0487E+04 |
| 6 | 0.89298 | -4.1282E+00 | 4.4471E+01 | 2.9344E+00 | -2.533E+02 | -4.2475E+02 | 3.4756E+03 |
| 7 | -5.8224 | -2.0766E+00 | 6.0519E+00 | -7.2777E+00 | -1.4366E+01 | 3.3116E+01 | -1.366E+01 |
| 8 | -3.6944 | -1.8624E+00 | 5.3892E+00 | -9.6768E+00 | 5.5155E+00 | 4.9208E+00 | -6.4993E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.24 | mm | 0.00839 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.3 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
