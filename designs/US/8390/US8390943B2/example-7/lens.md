# Camera lens, 7 elements, 17.1 mm, f/2.89

- lens: US8390943B2/example-7
- source: US8390943B2
- example: Example 7, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.1
- f_number: 2.89
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Optical system, and imaging apparatus
incorporating the same". It has 7 elements and 4 aspheric surfaces. The focal length is 17.1 mm at
f/2.89.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 6 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.856 | 0.95 | 1.53071 / 55.67 | element 1, asphere |
| 2 | 7.695 | 1.38 | air | asphere |
| 3 | 25.972 | 2.51 | 1.834 / 37.16 | element 2 |
| 4 | -23.01 | 0.69 | 1.48749 / 70.23 | element 3 |
| 5 | 87.649 | 1.82 | air |  |
| 6 | infinity | 4.13 | air | stop |
| 7 | -10.936 | 0.88 | 1.75211 / 25.05 | element 4 |
| 8 | 37.206 | 5.07 | 1.741 / 52.64 | element 5 |
| 9 | -10.225 | 0.12 | air |  |
| 10 | 32.122 | 3.65 | 1.53071 / 55.67 | element 6, asphere |
| 11 | -28.137 | 1.41 | air | asphere |
| 12 | -192.861 | 1 | 1.74077 / 27.79 | element 7 |
| 13 | 308.172 | 15.34 | air |  |
| 14 | infinity | 4.05 | 1.51633 / 64.14 |  |
| 15 | infinity | 2.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.149 | -4.30218E-07 | -1.9107E-09 | -1.12997E-08 |
| 2 | 0 | -1.09661E-07 | 1.92319E-06 | -1.45954E-07 |
| 10 | -0.009 | -3.20893E-05 | 2.74308E-08 | 3.01212E-11 |
| 11 | -0.007 | 6.07754E-06 | -3.48783E-08 | 6.28869E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.1 | mm | 0.0684 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 11, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
