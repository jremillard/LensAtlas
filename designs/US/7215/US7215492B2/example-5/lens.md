# Optical disc lens or collimator, 4 elements, 4.66 mm, f/3.2

- lens: US7215492B2/example-5
- source: US7215492B2
- example: Example 5, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.66
- f_number: 3.2
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup apparatus, and mobile terminal provided with image pickup apparatus". It has 4 elements
and 6 aspheric surfaces. The focal length is 4.66 mm at f/3.2, with a half field of 3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.27 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.096 | 0.74 | 1.58913 / 61.2 | element 1, asphere |
| 2 | 12.11 | 0.5 | air | asphere |
| 3 | 8.08 | 0.6 | 1.583 / 30 | element 2, asphere |
| 4 | 2.507 | 0.31 | air | conic |
| 5 | 8.432 | 1.81 | 1.5318 / 56 | element 3, conic |
| 6 | -1.255 | 0.54 | air | asphere |
| 7 | -7.649 | 0.7 | 1.583 / 30 | element 4, asphere |
| 8 | 1.78 | 1 | air | asphere |
| 9 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.187162 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 5.1365 | -1.2067E-02 | 9.3737E-03 | -1.4221E-02 | 0 | 0 |
| 2 | 23.56 | 2.0077E-02 | 2.5515E-02 | 0 | 0 | 0 |
| 3 | 1.4859 | -5.2756E-02 | 2.4346E-02 | -1.0665E-03 | 0 | 0 |
| 4 | -7.2873 | 0 | 0 | 0 | 0 | 0 |
| 5 | 14.682 | 0 | 0 | 0 | 0 | 0 |
| 6 | -3.0191 | -4.646E-02 | 1.5768E-02 | -3.9148E-03 | 3.3516E-04 | 5.9729E-05 |
| 7 | -50 | -3.6168E-02 | 9.4106E-03 | -2.2497E-03 | 1.6496E-04 | 7.8825E-06 |
| 8 | -8.4369 | -2.584E-02 | 5.3547E-03 | -8.3927E-04 | 5.5983E-05 | -8.7958E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.66 | mm | 0.0186 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.18 | mm | 0.006 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.187162). The
  patent means something else, or the number was misread.
