# Zoom lens for compact cameras, 3 elements, 26.06 to 49.79 mm, f/11.24 to 8.2

- lens: US5270867A/example-7
- source: US5270867A
- example: Example 7 in text.md
- type: zoom lens for compact cameras
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26.06 to 49.79
- f_number: 11.24 to 8.2
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens for compact cameras by Eastman Kodak Company from the patent "Compact zoom lens having a
weak front lens group". It has 3 elements and 2 aspheric surfaces. The focal length is 26.06 to
49.79 mm at f/11.24 to 8.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm); the Abbe number is printed beside it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d7 |
|---|---|---|---|---|
| 1 | 49.79 | 11.24 | 4.38 | 38.15313 |
| 2 | 34.65 | 9.4 | 7.21 | 20.22553 |
| 3 | 26.06 | 8.2 | 10.28 | 10.03212 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.6 | 1 | 1.689 / 31.2 | element 1 |
| 2 | 18.5185 | 1.3 | air | asphere |
| 3 | infinity | 3.68 | air | stop |
| 4 | -57.1 | 3 | 1.713 / 53.8 | element 2 |
| 5 | -9.32 | d5 | air |  |
| 6 | -10.6383 | 2 | 1.575 / 41.5 | element 3, asphere |
| 7 | -203.4 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.51E-04 | 1.93E-05 | -2.15E-05 | 5.32E-06 | -4.17E-07 | 0 |
| 6 | -0.577 | -5.01E-05 | -1.3E-06 | 6.58E-08 | -2.09E-09 | 3.15E-11 | -1.81E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.79 | mm | 0.2 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 34.65 | mm | 0.2 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 26.06 | mm | 0.2 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths calculated from the table are up to 0.1 % longer than the printed ones.
- Clear apertures, surface by surface: 5.85, 4.9, 4.41, 8.34, 9.76, 15.6, 21.2.
- The patent prints the focal lengths of the groups of example 5 here once more.
- Examples 6, 8, 9 and 10 of this patent are the same lenses as examples 1 to 4 of US5270861A and
  are filed there.
- The table was read by an AI from the text of the patent and traced before it was taken.
