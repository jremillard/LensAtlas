# Camera lens, 6 elements, 35.9 mm, f/1.85

- lens: US8896941B2/table-4
- source: US8896941B2
- example: Table 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.9
- f_number: 1.85
- half_field_deg: 22.86
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Image capturing lens, optical apparatus having
same, and method for manufacturing image-capturing lens". It has 6 elements and one aspheric
surface. The focal length is 35.9 mm at f/1.85, with a half field of 22.86 degrees.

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
- Half field: 22.86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.219 | 1.4 | 1.58913 / 61.18 | element 1 |
| 2 | 26.7689 | 9.51 | air |  |
| 3 | 29.8387 | 4.91 | 1.804 / 46.58 | element 2 |
| 4 | 703.4539 | 0.1 | air |  |
| 5 | 21.2098 | 4.32 | 1.84666 / 23.78 | element 3 |
| 6 | 15.9246 | 5.69 | air |  |
| 7 | infinity | 13.349 | air | stop |
| 8 | -13.6299 | 1.46 | 1.84666 / 23.78 | element 4 |
| 9 | -73.5907 | 0.15 | air |  |
| 10 | -87.6775 | 5.91 | 1.74443 / 49.55 | element 5, asphere |
| 11 | -18.4345 | 0.1 | air |  |
| 12 | 601.1271 | 4.87 | 1.804 / 46.58 | element 6 |
| 13 | -29.809 | 37.3663 | air |  |
| 14 | infinity | 1.5 | 1.51633 / 64.15 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -1.7876E-05 | 3.0218E-08 | -2.3459E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.9 | mm | 0.144 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.86 deg | 14.1 | mm | 0.282 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 14.75): 2ω = 45.6 with f = 36 gives a calculated image height
  of 14.75, but Y = 14.10 is printed (same value as in all other examples).
