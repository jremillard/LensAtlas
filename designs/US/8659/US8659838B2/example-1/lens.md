# Optical disc lens or collimator, 5 elements, 4.644 mm, f/2.88

- lens: US8659838B2/example-1
- source: US8659838B2
- example: Example 1, in text.md
- type: optical disc lens or collimator
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.644
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup device provided with image pickup lens, and mobile terminal provided with image pickup
device". It has 5 elements and 10 aspheric surfaces. The focal length is 4.644 mm at f/2.88.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.11 | 0.71 | 1.5447 / 56.15 | element 1, asphere |
| 2 | -12.785 | 0.02 | air | asphere |
| 3 | infinity | 0.065 | air | stop |
| 4 | 4.589 | 0.3 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.796 | 0.41 | air | asphere |
| 6 | -11.62 | 0.71 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -2.78 | 0.655 | air | asphere |
| 8 | -1.739 | 0.71 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -1.083 | 0.54 | air | asphere |
| 10 | -3.659 | 0.45 | 1.5447 / 56.15 | element 5, asphere |
| 11 | 2.252 | 0.6 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.13735 | -1.3036E-03 | -2.4955E-03 | -1.8625E-03 | 1.6362E-03 | 1.8966E-03 | -3.715E-03 |
| 2 | 19.838 | 2.2024E-02 | -4.0466E-03 | -3.1273E-03 | -5.2809E-03 | -1.4438E-02 | 1.8082E-03 |
| 4 | -3.3496 | -5.259E-02 | 6.3796E-02 | -3.578E-02 | -2.4538E-02 | -2.9979E-02 | 3.7822E-02 |
| 5 | -5.3443 | 2.9361E-02 | 4.1589E-02 | -1.4496E-02 | -1.8974E-02 | 9.2883E-03 | -7.1841E-04 |
| 6 | -24.906 | -2.8092E-02 | 6.297E-04 | 2.4347E-02 | 5.1055E-03 | 1.9818E-03 | -3.8256E-03 |
| 7 | 0.91778 | -1.1965E-02 | 6.0936E-04 | 5.6509E-05 | 1.8772E-03 | 9.2145E-04 | 1.5745E-04 |
| 8 | -0.032381 | -1.8659E-02 | 2.2732E-02 | 2.8373E-03 | -2.1079E-03 | 3.7337E-04 | 8.3156E-05 |
| 9 | -2.6643 | -8.0075E-02 | 2.7407E-02 | -1.6951E-03 | 8.7135E-05 | -3.6247E-05 | 5.2211E-07 |
| 10 | -29.994 | -4.1731E-02 | 7.026E-03 | -7.5662E-05 | -1.2628E-04 | 2.2481E-05 | -1.3539E-06 |
| 11 | -12.896 | -2.9764E-02 | 4.2341E-03 | -7.0746E-04 | 8.4266E-05 | -6.3061E-06 | 2.2426E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.644 | mm | 0.0186 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.086 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| ih | image height of the chief ray, magnitude | None deg | 3.528 | mm | 0.0706 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.242875). The
  patent means something else, or the number was misread.
