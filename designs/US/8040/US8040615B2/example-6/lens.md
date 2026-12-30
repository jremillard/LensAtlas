# Zoom lens, 11 elements, 6.5 mm, f/3.5

- lens: US8040615B2/example-6
- source: US8040615B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.5
- f_number: 3.5
- half_field_deg: 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus equipped
therewith". It has 11 elements and 4 aspheric surfaces. The focal length is 6.5 mm at f/3.5, with a
half field of 4.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.096 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.9678 | 1.4 | 1.94595 / 17.98 | element 1 |
| 2 | 21.021 | 6.1 | 1.49782 / 82.56 | element 2 |
| 3 | 339.322 | 0.1 | air |  |
| 4 | 17.2833 | 4.7 | 1.49782 / 82.56 | element 3, asphere |
| 5 | 132.3282 | 0.9 | air |  |
| 6 | -1236.7392 | 1 | 1.85049 / 40.19 | element 4 |
| 7 | 5.0328 | 2.2 | air | asphere |
| 8 | -38.8019 | 1 | 1.883 / 40.77 | element 5 |
| 9 | 11.0291 | 0.9 | air |  |
| 10 | 11.6547 | 1.6 | 1.94595 / 17.98 | element 6 |
| 11 | 96.0997 | 15.13311 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 4.8302 | 1.8 | 1.48749 / 70.45 | element 7, asphere |
| 14 | 11.7906 | 0.1 | air |  |
| 15 | 9.025 | 1 | 1.83481 / 42.72 | element 8 |
| 16 | 5.3685 | 0.8 | air |  |
| 17 | -83.9696 | 1.7 | 1.49782 / 82.56 | element 9 |
| 18 | -10.6798 | 0 | air |  |
| 19 | infinity | 5.38098 | air |  |
| 20 | 9.844 | 1 | 2.00069 / 25.46 | element 10 |
| 21 | 6.478 | 3.5 | 1.49782 / 82.56 | element 11 |
| 22 | -21.765 | 6.87253 | air | asphere |
| 23 | infinity | 1.6 | 1.54437 / 70.51 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 26 | infinity | 3.950831 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.5496 | 6.129E-06 | 4.7568E-09 | 0 |
| 7 | -0.7504 | 3.6388E-04 | 7.0012E-06 | -1.3653E-08 |
| 13 | -0.8329 | 1.5414E-04 | 2.2849E-05 | -9.8908E-07 |
| 22 | 0 | -1.1666E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.5 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.20934 | mm | 0.0168 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 3.95083). The
  patent means something else, or the number was misread.
- The space after surface 5, 11, 19, 22 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
