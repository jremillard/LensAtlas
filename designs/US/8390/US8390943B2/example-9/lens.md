# Camera lens, 7 elements, 18.26 mm, f/2.89

- lens: US8390943B2/example-9
- source: US8390943B2
- example: Example 9, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.26
- f_number: 2.89
- half_field_deg: 34.085
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Optical system, and imaging apparatus
incorporating the same". It has 7 elements and 3 aspheric surfaces. The focal length is 18.26 mm at
f/2.89, with a half field of 34.085 degrees. The table gives it focused at infinity and at one near
distance, to a magnification of -0.11.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.085 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d12 | d14 |
|---|---|---|---|
| 1 | infinity | 2.49 | 15.38 |
| 2 | 149.97 | 6.63 | 11.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.053 | 2 | 1.53071 / 55.67 | element 1, asphere |
| 2 | 171.562 | 0.7 | air |  |
| 3 | -183.02 | 0.7 | 1.48749 / 70.23 | element 2 |
| 4 | 11.398 | 4.16 | air |  |
| 5 | 23.95 | 1.86 | 1.834 / 37.16 | element 3 |
| 6 | -79.853 | 1.05 | air |  |
| 7 | infinity | 4.71 | air | stop |
| 8 | -9.271 | 1.41 | 1.75211 / 25.05 | element 4 |
| 9 | -80 | 5.59 | 1.72916 / 54.68 | element 5 |
| 10 | -11.558 | 0.17 | air |  |
| 11 | 29.822 | 2.7 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -26.108 | d12 | air | asphere |
| 13 | -322.51 | 1 | 1.84666 / 23.78 | element 7 |
| 14 | 87 | d14 | air |  |
| 15 | infinity | 4.05 | 1.51633 / 64.14 |  |
| 16 | infinity | 2.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 16.282 | 4.4797E-08 | -4.18587E-08 | 0 |
| 11 | -0.143 | -2.55896E-05 | 6.06481E-08 | -4.60179E-10 |
| 12 | -1.287 | 1.85888E-05 | 1.6878E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.26 | mm | 0.073 | printed | lens table of Example 9 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 2.06 | mm | 0.05 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 12, 14 of the patent change with the object distance. The table gives all
  printed settings.
- The patent prints the distance from the object to the image plane, 200 mm. The object distance
  from surface 1 follows from it.
