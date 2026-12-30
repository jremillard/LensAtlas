# Camera lens, 7 elements, 18.26 mm, f/2.89

- lens: US8390943B2/example-9
- source: US8390943B2
- example: Example 9, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.26
- f_number: 2.89
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Optical system, and imaging apparatus
incorporating the same". It has 7 elements and 3 aspheric surfaces. The focal length is 18.26 mm at
f/2.89.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.35 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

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
| 12 | -26.108 | 2.49 | air | asphere |
| 13 | -322.51 | 1 | 1.84666 / 23.78 | element 7 |
| 14 | 87 | 15.38 | air |  |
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
| f | focal length |  | 18.26 | mm | 0.073 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 12, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
