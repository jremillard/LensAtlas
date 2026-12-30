# Zoom lens for compact cameras, 3 elements, 25.92 to 50.07 mm, f/11.24 to 8.2

- lens: US5270867A/example-3
- source: US5270867A
- example: Example 3 in text.md
- type: zoom lens for compact cameras
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.92 to 50.07
- f_number: 11.24 to 8.2
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens for compact cameras by Eastman Kodak Company from the patent "Compact zoom lens having a
weak front lens group". It has 3 elements and 3 aspheric surfaces. The focal length is 25.92 to
50.07 mm at f/11.24 to 8.2. The table gives 3 positions.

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
| 1 | 50.07 | 11.24 | 5.75 | 37.66197 |
| 2 | 34.61 | 9.4 | 8.57 | 19.87729 |
| 3 | 25.92 | 8.2 | 11.63 | 9.793632 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.303 | 1.4 | 1.535 / 40.5 | element 1, asphere |
| 2 | 10.75 | 0.3 | air |  |
| 3 | infinity | 2.79 | air | stop |
| 4 | 42.95 | 3.6 | 1.492 / 57.4 | element 2 |
| 5 | -6.99301 | d5 | air | asphere |
| 6 | -10.2041 | 2 | 1.535 / 40.5 | element 3, asphere |
| 7 | -690.15 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.51E-04 | 6.06E-05 | 1.21E-05 | -1.35E-05 | 3.22E-06 | -2.6E-07 |
| 5 | -0.999 | -3.11E-04 | -1.72E-06 | -8.13E-07 | 8.48E-08 | -3.73E-09 | 5.82E-11 |
| 6 | -0.81 | -4.56E-05 | -4.74E-06 | 2.42E-07 | -7.65E-09 | 1.13E-10 | -6.55E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.07 | mm | 0.37 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 34.61 | mm | 0.37 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 25.92 | mm | 0.37 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths calculated from the table are up to 0.7 % longer than the printed ones. The
  patent prints the curvatures of the aspheric surfaces with three digits only. This explains the
  difference.
- Clear apertures, surface by surface: 4.45, 4.41, 4.42, 8.22, 9.5, 15.42, 21.55.
- Examples 6, 8, 9 and 10 of this patent are the same lenses as examples 1 to 4 of US5270861A and
  are filed there.
- The table was read by an AI from the text of the patent and traced before it was taken.
