# Zoom lens, 11 elements, 5.944 mm, f/2.81

- lens: US7164543B2/example-5
- source: US7164543B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.944
- f_number: 2.81
- half_field_deg: 34.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 11 elements and 2
aspheric surfaces. The focal length is 5.944 mm at f/2.81, with a half field of 34.07 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.0664 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.9689 | 0.8 | 1.883 / 40.77 | element 1 |
| 2 | 6.1015 | 1.65 | air |  |
| 3 | infinity | 7.5 | 1.883 / 40.77 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | -25.0938 | 0.8 | 1.883 / 40.77 | element 2 |
| 6 | 42.396 | 1.8 | 1.82114 / 24.06 | element 3 |
| 7 | -20.3866 | 13.69492 | air | asphere |
| 8 | infinity | 0 | air | stop |
| 9 | 7.5092 | 2 | 1.58913 / 61.18 | element 4, asphere |
| 10 | -25.9681 | 0.2 | air |  |
| 11 | 12.7999 | 2 | 1.497 / 81.61 | element 5 |
| 12 | -12.7999 | 1.5 | 1.62004 / 36.26 | element 6 |
| 13 | 5.2389 | 1 | air |  |
| 14 | 25.684 | 1.2 | 1.6779 / 55.34 | element 7 |
| 15 | 417.9839 | 1.02696 | air |  |
| 16 | 10.6526 | 1.3 | 1.497 / 81.61 | element 8 |
| 17 | 28.1536 | 0.2 | air |  |
| 18 | 7.9033 | 1.2 | 1.80518 / 25.43 | element 9 |
| 19 | 6.3799 | 4.02442 | air |  |
| 20 | 9.8324 | 0.8 | 1.6485 / 53.03 | element 10 |
| 21 | 6.4986 | 0.8 | air |  |
| 22 | 14.858 | 1.9 | 1.58913 / 61.18 | element 11 |
| 23 | -18.3676 | 0.3 | air |  |
| 24 | infinity | 1.66 | 1.54437 / 70.51 |  |
| 25 | infinity | 0.4418 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.56718 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -2.9459 | -1.5542E-04 | -2.1659E-06 | 2.6492E-08 |
| 9 | -0.9755 | 6.4179E-06 | -9.147E-07 | 4.9033E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.943801 | mm | 0.0238 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.59168 | mm | 0.006 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.56718). The
  patent means something else, or the number was misread.
- The space after surface 7, 15, 19 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
