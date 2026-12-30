# Zoom lens, 10 elements, 5.943 mm, f/2.73

- lens: US7164543B2/table-1
- source: US7164543B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.943
- f_number: 2.73
- half_field_deg: 33.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 10 elements and 2
aspheric surfaces. The focal length is 5.943 mm at f/2.73, with a half field of 33.99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.9925 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.0602 | 0.8 | 1.882997 / 40.76 | element 1 |
| 2 | 5.9822 | 1.6 | air |  |
| 3 | infinity | 7.5 | 1.882997 / 40.76 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | -25.6568 | 0.8 | 1.882997 / 40.76 | element 2 |
| 6 | 19.5373 | 1.6 | 1.79491 / 25.62 | element 3 |
| 7 | -20.4288 | 13.37695 | air | asphere |
| 8 | infinity | 0.2 | air | stop |
| 9 | 6.4817 | 2 | 1.589129 / 61.25 | element 4, asphere |
| 10 | -3792.6024 | 0.7 | air |  |
| 11 | 12.0466 | 1 | 1.84666 / 23.78 | element 5 |
| 12 | 5.733 | 0.8 | air |  |
| 13 | 29.9788 | 1.3 | 1.696797 / 55.53 | element 6 |
| 14 | -36.023 | 0.79704 | air |  |
| 15 | 11.0078 | 1.3 | 1.496999 / 81.54 | element 7 |
| 16 | 25.5827 | 0.2 | air |  |
| 17 | 9.6134 | 2.4 | 1.84666 / 23.78 | element 8 |
| 18 | 6.65 | 3.60221 | air |  |
| 19 | 11.1556 | 1 | 1.882997 / 40.76 | element 9 |
| 20 | 7.6371 | 2 | air |  |
| 21 | 16.1406 | 1.6 | 1.696797 / 55.53 | element 10 |
| 22 | -25.8938 | 0.5 | air |  |
| 23 | infinity | 1.66 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.739815 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 14.8396 | 5.9983E-05 | 5.6078E-06 | -2.6503E-07 | 1.8373E-08 |
| 9 | -0.9099 | 8.4696E-05 | 2.0547E-06 | -4.2671E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.9431 | mm | 0.0238 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.7632 | mm | 0.006 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.739815). The
  patent means something else, or the number was misread.
- The space after surface 7, 14, 18 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
