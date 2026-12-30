# Zoom lens for compact cameras, 3 elements, 26.06 to 50.01 mm, f/11.24 to 8.2

- lens: US5270867A/example-4
- source: US5270867A
- example: Example 4 in text.md
- type: zoom lens for compact cameras
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26.06 to 50.01
- f_number: 11.24 to 8.2
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens for compact cameras by Eastman Kodak Company from the patent "Compact zoom lens having a
weak front lens group". It has 3 elements and 3 aspheric surfaces. The focal length is 26.06 to
50.01 mm at f/11.24 to 8.2. The table gives 3 positions.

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
| 1 | 50.01 | 11.24 | 7.35 | 35.51235 |
| 2 | 34.65 | 9.4 | 10.97 | 17.6079 |
| 3 | 26.06 | 8.2 | 14.85 | 7.526117 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.13 | 1.4 | 1.59 / 30.9 | element 1 |
| 2 | 66.6667 | 1.3 | air | asphere |
| 3 | infinity | 1.98 | air | stop |
| 4 | 46.89 | 3.6 | 1.492 / 57.4 | element 2 |
| 5 | -8 | d5 | air | asphere |
| 6 | -11.6279 | 2 | 1.535 / 40.5 | element 3, asphere |
| 7 | -700.15 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 4.77E-04 | 1.76E-06 | -4.26E-06 | 7.84E-07 | -2.06E-08 | 0 |
| 5 | -1.126 | -1.61E-04 | -3.62E-05 | 6.11E-06 | -5.64E-07 | 2.59E-08 | -4.65E-10 |
| 6 | -0.653 | -4.84E-05 | -1.57E-06 | 5.42E-08 | -1.43E-09 | 1.87E-11 | -9.57E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.01 | mm | 0.99 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 34.65 | mm | 0.99 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 26.06 | mm | 0.99 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths calculated from the table are up to 1.8 % shorter than the printed ones. The
  patent prints the curvatures of the aspheric surfaces with three digits only. This explains the
  difference.
- Clear apertures, surface by surface: 6.12, 4.9, 4.72, 6.44, 8.45, 17.17, 23.99.
- Examples 6, 8, 9 and 10 of this patent are the same lenses as examples 1 to 4 of US5270861A and
  are filed there.
- The table was read by an AI from the text of the patent and traced before it was taken.
