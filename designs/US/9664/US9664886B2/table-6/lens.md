# Tube lens with aspheres, 7 elements, 180 mm

- lens: US9664886B2/table-6
- source: US9664886B2
- example: Example 6, tube lens 60, in text.md
- type: microscope tube lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- numerical_aperture: 0.07
- wavelength_um: 0.5876
- reading: AI

## Description

A tube lens by Olympus Corporation for microscopes with a large, evenly sharp picture. It has seven
elements, three of them with aspheric surfaces, and takes the parallel light of the objective to the
camera.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 162.2 in front of surface 1, as printed in the patent.
- Entrance pupil diameter 25.2.
- Field: image heights up to 15.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.094 | 8.64 | 1.497 / 81.54 | asphere |
| 2 | 430.3744 | 2.5322 | air | asphere |
| 3 | 40.6782 | 14.02 | 1.497 / 81.54 |  |
| 4 | -1456.2435 | 5.9978 | 1.51633 / 64.14 |  |
| 5 | 31.4159 | 19.7771 | air |  |
| 6 | -71.3563 | 8.012 | 1.72047 / 34.71 |  |
| 7 | -352.2736 | 7.8017 | 1.43875 / 94.93 |  |
| 8 | -73.5208 | 14.6525 | air |  |
| 9 | -802.0276 | 5.8765 | 1.43875 / 94.93 | asphere |
| 10 | -159.9876 | 0.2926 | air | asphere |
| 11 | 102.985 | 16.3333 | 1.834 / 37.16 | asphere |
| 12 | 167.4128 | 111.8960111 | air | asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 1 | -2 | 2.27E-04 | 1.64E-06 | 1.2E-09 | 1.02E-12 |
| 2 | -0.0716 | 7.2E-05 | 1.75E-06 | 1.41E-09 | 1.29E-12 |
| 9 | -0.1061 | 3.32E-04 | 3.98E-06 | -6.42E-09 | 4.6E-12 |
| 10 | 0 | -3.9518E-04 | 3.36E-06 | -7.13E-09 | 4.42E-12 |
| 11 | 0 | -9.02E-05 | 4.16E-08 | 1.62E-09 | -1.27E-12 |
| 12 | 0 | 7.75E-05 | 1.17E-07 | 3.29E-09 | -2.4E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.36 | printed | data of example 6 |
| bf | paraxial focus from the last surface of the table |  | 111.896 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the conic constants of surfaces 10, 11 and 12 are printed -159.9876, 102.985
  and 167.4128, which are the radii of these surfaces. They are taken as 0. The light on the axis
  then meets within 0.03 waves at NA 0.07; with the printed numbers it misses by a hundred waves.
- Aperture: 2 × 180 mm × the printed NA of 0.07.
- Field: the field number is 30 mm.
- The terms A2 of the patent change the focal length: the vertex radius is not the printed one
  alone.
- The table was read by an AI from the text of the patent and traced before it was taken.
