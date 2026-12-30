# Telephoto lens, 6 elements, 70 mm, f/1.85

- lens: US11835692B2/example-3
- source: US11835692B2
- example: Example 3, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 70
- f_number: 1.85
- half_field_deg: 6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus having the same". It has 6 elements and 2 aspheric surfaces. The focal length is 70 mm at
f/1.85, with a half field of 6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 6 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.334 | 5.8 | 1.8061 / 40.9 | element 1 |
| 2 | 185.916 | 0.2 | air |  |
| 3 | 22.947 | 9 | 1.6968 / 55.5 | element 2 |
| 4 | 135.554 | 1.5 | 1.8 / 29.8 | element 3 |
| 5 | 15.457 | 6.7 | air |  |
| 6 | infinity | 7 | air | stop |
| 7 | -34.225 | 1.5 | 1.6727 / 32.1 | element 4 |
| 8 | -500 | 2.75 | air |  |
| 9 | -39.888 | 5 | 1.5311 / 55.9 | element 5, asphere |
| 10 | -27.362 | 2.45 | air | asphere |
| 11 | 161.836 | 5 | 1.76385 / 48.5 | element 6 |
| 12 | -50.994 | 36.618081 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | -2.44755E-05 | -1.15532E-07 | 4.82289E-11 | 3.50956E-12 | -3.6645E-14 |
| 10 | 0 | -1.53594E-05 | -6.43135E-08 | -4.65667E-11 | 7.05869E-13 | -8.22743E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70 | mm | 0.28 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.62 | mm | 0.146 | printed | lens table of Example 3 in text.md |
| ih | image height of the chief ray, magnitude | 6.0 deg | 21.64 | mm | 0.433 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 7.36585). The
  patent means something else, or the number was misread.
