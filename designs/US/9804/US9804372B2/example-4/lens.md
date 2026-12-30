# Camera lens, 9 elements, 29.02 mm, f/3.6

- lens: US9804372B2/example-4
- source: US9804372B2
- example: Example 4, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.02
- f_number: 3.6
- half_field_deg: 25.21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and imaging apparatus
including the same". It has 9 elements and 3 aspheric surfaces. The focal length is 29.02 mm at
f/3.6, with a half field of 25.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.704 | 0.7 | 1.55332 / 71.7 | element 1 |
| 2 | 11.509 | 0.77 | air | asphere |
| 3 | -119.484 | 0.94 | 1.85478 / 24.8 | element 2 |
| 4 | -39.215 | 5 | air |  |
| 5 | -26.95 | 0.6 | 1.7725 / 49.6 | element 3 |
| 6 | -79.036 | 1.46 | air |  |
| 7 | infinity | 10.97 | air | stop |
| 8 | 19.248 | 3.83 | 1.52249 / 59.8 | element 4 |
| 9 | -34.893 | 4.18 | air |  |
| 10 | -21.218 | 0.7 | 1.85478 / 24.8 | element 5 |
| 11 | -139.045 | 2.29 | 1.497 / 81.5 | element 6 |
| 12 | -24.26 | 0.15 | air |  |
| 13 | 39.372 | 5.01 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -17.335 | 4.01 | air | asphere |
| 15 | -262.821 | 1.1 | 1.95906 / 17.5 | element 8 |
| 16 | -79.554 | 0.7 | 1.60311 / 60.6 | element 9 |
| 17 | 16.537 | 30.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.966626 | 5.74673E-05 | 1.39554E-06 | -4.71623E-08 | 2.23239E-10 |
| 13 | -6.2351 | -4.93924E-05 | -1.61181E-07 | -1.33657E-09 | -2.49433E-11 |
| 14 | 0.620925 | 5.48865E-05 | -9.5389E-08 | -2.28298E-10 | -1.68527E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.02 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 30.21 | mm | 0.121 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent also prints spaces for -0.5x and -1.0x. With them the image distances come out as
  printed only for a parallel beam, so the printed image distances are not those of a near object.
  These positions are left out.
- Surface 17 has the star of an asphere in the table, but no aspheric data are printed for it.
