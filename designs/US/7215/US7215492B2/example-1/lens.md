# Optical disc lens or collimator, 4 elements, 4.67 mm, f/3.6

- lens: US7215492B2/example-1
- source: US7215492B2
- example: Example 1, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.67
- f_number: 3.6
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup apparatus, and mobile terminal provided with image pickup apparatus". It has 4 elements
and 6 aspheric surfaces. The focal length is 4.67 mm at f/3.6, with a half field of 3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.4 | 0.95 | 1.58913 / 61.2 | element 1, asphere |
| 2 | -48.443 | 0.65 | air | asphere |
| 3 | -16.476 | 0.6 | 1.583 / 30 | element 2, asphere |
| 4 | 2.973 | 0.31 | air | conic |
| 5 | 13.849 | 1.75 | 1.5318 / 56 | element 3, conic |
| 6 | -1.34 | 0.1 | air | asphere |
| 7 | 2.491 | 0.75 | 1.583 / 30 | element 4, asphere |
| 8 | 1.012 | 1 | air | asphere |
| 9 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.616311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 5.6027 | -2.2016E-02 | 1.2881E-02 | -1.724E-02 | 0 | 0 |
| 2 | 50 | -6.3364E-03 | 1.5278E-02 | 0 | 0 | 0 |
| 3 | 50 | -7.0297E-02 | 2.3018E-02 | -1.6548E-03 | 0 | 0 |
| 4 | -17.846 | 0 | 0 | 0 | 0 | 0 |
| 5 | 37.227 | 0 | 0 | 0 | 0 | 0 |
| 6 | -3.7663 | -5.4118E-02 | 1.5337E-02 | -3.4802E-03 | 5.2167E-04 | 2.3861E-06 |
| 7 | -1.7611 | -8.3633E-02 | 1.6505E-02 | -1.7409E-03 | 8.9416E-05 | -1.227E-06 |
| 8 | -3.6722 | -4.6783E-02 | 8.8083E-02 | -1.135E-03 | 7.934E-05 | -2.4483E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.67 | mm | 0.0187 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.61 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.616311). The
  patent means something else, or the number was misread.
