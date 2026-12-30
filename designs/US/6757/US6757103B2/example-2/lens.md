# Zoom lens, 10 elements, 36.03 to 101.73 mm, f/3.87 to 8.28

- lens: US6757103B2/example-2
- source: US6757103B2
- example: Numerical example 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.03 to 101.73
- f_number: 3.87 to 8.28
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical equipment using the
same". It has 10 elements and 1 aspheric surface. The focal length is 36.03 to 101.73 mm at f/3.87
to 8.28. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the d line, first
  order. At another wavelength λ the path is φ λ / 587.56. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d7 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 36.03 | 3.87 | 1.39 | 3.2 | 15.15 | 4.869356 |
| 2 | 59.95 | 5.73 | 7.1 | 2.84 | 7.02 | 24.43658 |
| 3 | 101.73 | 8.28 | 13.77 | 2.07 | 0.8 | 53.763 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -70.174 | 1.5 | 1.805 / 25.43 | element 1 |
| 2 | -678.108 | 0.15 | air |  |
| 3 | 24.929 | 2.89 | 1.603 / 60.7 | element 2 |
| 4 | -173.767 | d4 | air |  |
| 5 | -22.824 | 1.5 | 1.487 / 70.21 | element 3 |
| 6 | 29.767 | 1.55 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 352.02 | 1.5 | 1.487 / 70.21 | element 4 |
| 9 | -1059.287 | 0.15 | air |  |
| 10 | 15.268 | 2.36 | 1.805 / 25.43 | element 5 |
| 11 | -157.216 | 1.25 | air |  |
| 12 | -394.9 | 1.5 | 1.805 / 25.43 | element 6 |
| 13 | 8.529 | 3.36 | 1.583 / 59.38 | element 7 |
| 14 | -27.215 | d14 | air | asphere |
| 15 | -21.972 | 3.36 | 1.847 / 23.78 | element 8 |
| 16 | -15.101 | 0.15 | air |  |
| 17 | -16.045 | 1.8 | 1.697 / 55.53 | element 9 |
| 18 | -236.917 | 2.14 | air |  |
| 19 | -38.886 | 1.8 | 1.697 / 55.53 | element 10, diffractive |
| 20 | -153.184 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 5.791E-05 | 1.525E-07 | -4.842E-09 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 19 | 1.233E-04 | 8.538E-07 | -1.123E-08 | 3.251E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.03 | mm | 0.144 | printed | Numerical example 2 in text.md |
| f_2 | focal length | position 2 | 59.95 | mm | 0.24 | printed | Numerical example 2 in text.md |
| f_3 | focal length | position 3 | 101.73 | mm | 0.407 | printed | Numerical example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, … of the patent belong to h², h⁴, … and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal lengths follow.
- The marks *D and *AL stand between two rows. The asphere is surface 14: only there does the light
  on the axis focus. The diffractive surface is taken as surface 19 in the same way.
- Misprint corrected: r2 is printed as -78.108. With it the focal lengths are 24.8, 35.4 and 46.3;
  of all changes of one digit only -678.108 gives the printed focal lengths at all three positions
  (within 0.2 %).
- The table was read by an AI from the text of the patent and traced before it was taken.
