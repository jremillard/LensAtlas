# Camera lens, 8 elements, 12.287 mm, f/2.83

- lens: US8248716B2/example-3
- source: US8248716B2
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 12.287
- f_number: 2.83
- half_field_deg: 45.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Imaging optical system, and imaging
apparatus incorporating the same". It has 8 elements and 3 aspheric surfaces. The focal length is
12.287 mm at f/2.83, with a half field of 45.2 degrees. The table gives it focused at infinity and
at one near distance, to a magnification of -0.076.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d15 | d17 |
|---|---|---|---|
| 1 | infinity | 2.1283 | 15.903184 |
| 2 | 152.1 | 0.81692 | 17.214584 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.991 | 1.3 | 1.741 / 52.64 | element 1 |
| 2 | 8.7 | 2.813 | air |  |
| 3 | 15.201 | 1.5 | 1.497 / 81.54 | element 2 |
| 4 | 7.248 | 2.82 | air | asphere |
| 5 | 12.268 | 2.842 | 1.90366 / 31.32 | element 3 |
| 6 | 105.059 | 2.275 | air |  |
| 7 | -18.65 | 1.64 | 1.48749 / 70.23 | element 4 |
| 8 | -11.455 | 1.263 | air |  |
| 9 | infinity | 2.207 | air | stop |
| 10 | -6.945 | 0.7 | 1.84666 / 23.78 | element 5 |
| 11 | -59.552 | 0.1 | air |  |
| 12 | 109.913 | 4.256 | 1.72916 / 54.68 | element 6 |
| 13 | -9.978 | 0.1 | air |  |
| 14 | -22.042 | 2.25 | 1.53113 / 55.8 | element 7, asphere |
| 15 | -12.471 | d15 | air | asphere |
| 16 | 24.893 | 3.806 | 1.53113 / 55.8 | element 8 |
| 17 | -137.292 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -2.3503E-04 | -5.0402E-06 | 4.6076E-08 | -1.8927E-09 | 0 |
| 14 | 0 | -7.6376E-05 | 2.4694E-06 | -7.1225E-09 | 0 | 0 |
| 15 | 0 | 5.5064E-05 | 2.7701E-06 | -1.3255E-08 | 6.3187E-10 | -5.5319E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.287 | mm | 0.0491 | printed | lens table of Example 3 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 17.2146 | mm | 0.069 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 15 of the patent changes with the object distance. The table gives all
  printed settings.
- The patent prints the distance from the object to the image plane, 200 mm. The object distance
  from surface 1 follows from it.
