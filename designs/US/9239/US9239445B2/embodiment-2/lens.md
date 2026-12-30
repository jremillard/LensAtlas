# Miniature camera lens, 3 elements, 1.007 mm, f/2.8

- lens: US9239445B2/embodiment-2
- source: US9239445B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.007
- f_number: 2.8
- half_field_deg: 41.38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Miniaturized lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 1.007 mm at f/2.8, with a
half field of 41.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.375 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.762649 | 0.3081297 | 1.5441 / 56.093602 | 21 in the patent, element 1, asphere |
| 2 | 1.230835 | 0.1580928 | air | 22 in the patent, asphere |
| 3 | infinity | 0.1637645 | air | 23 in the patent, stop |
| 4 | 3.906848 | 0.6088281 | 1.5441 / 56.093602 | 24 in the patent, element 2, asphere |
| 5 | -0.2984624 | 0.02 | air | 25 in the patent, asphere |
| 6 | 2.704055 | 0.2220229 | 1.635505 / 23.901341 | 26 in the patent, element 3, asphere |
| 7 | 0.4256271 | 0.1321043 | air | 27 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.167336 | 28 in the patent |
| 9 | infinity | 0.4787061 | air | 29 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.7561355E+00 | -4.7483345E+00 | 2.870249E+01 | -8.7058066E+01 | 1.563113E+02 | 0 |
| 2 | -2.691988 | 4.9768916E+00 | 1.2253923E+01 | -5.6516492E+02 | 1.1422626E+04 | -5.5088931E+04 | 0 |
| 4 | 79.55649 | 4.9135067E-01 | -2.9609457E+01 | 2.7028075E+02 | 3.8665537E+02 | -1.681002E+04 | 9.3089076E+04 |
| 5 | -0.8902057 | 5.27478E+00 | -4.7780443E+01 | 2.1954188E+02 | -2.2385741E+02 | -2.2325315E+03 | 7.8202745E+03 |
| 6 | -235.3527 | -1.0821187E+00 | -1.2599217E+01 | 6.0170011E+01 | -9.9428194E+01 | 8.7242637E+01 | 1.1888525E+02 |
| 7 | -7.103345 | -1.6647726E+00 | 3.3803867E+00 | -5.9186668E+00 | 1.4089898E+01 | -2.9840437E+01 | 3.883636E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.007 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface with power |  | 2 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.821604). The
  patent means something else, or the number was misread.
