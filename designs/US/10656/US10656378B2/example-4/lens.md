# Wide-angle lens, 5 elements, 0.96 mm, f/2

- lens: US10656378B2/example-4
- source: US10656378B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.96
- f_number: 2
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 6
aspheric surfaces. The focal length is 0.96 mm at f/2, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.52355 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.0909 | 1 | 1.744 / 44.72 | element 1 |
| 2 | 2.904 | 2.7962 | air |  |
| 3 | 28 | 0.5 | 1.535 / 56.16 | element 2, asphere |
| 4 | 1.8 | 0.6288 | air | asphere |
| 5 | 7.6889 | 1.9698 | 1.661 / 20.37 | element 3, asphere |
| 6 | -130.3722 | 1.0471 | air | asphere |
| 7 | infinity | 0.286 | air | stop |
| 8 | 2.167 | 1.9165 | 1.55 / 75.5 | element 4 |
| 9 | -1.8443 | 0.05 | air |  |
| 10 | 10.392 | 0.5857 | 1.661 / 20.37 | element 5, asphere |
| 11 | 6.4423 | 0.3301 | air | asphere |
| 12 | infinity | 0.61 | 1.517 / 64.17 |  |
| 13 | infinity | 1.251 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.252826E-01 | -8.834606E-02 | 2.562461E-02 | -3.969624E-03 | 3.241312E-04 | -1.096162E-05 |
| 4 | -0.07111143 | 2.558687E-01 | -9.7454E-02 | -1.744333E-02 | 1.055979E-02 | -1.256678E-03 | 0 |
| 5 | -0.00000004700081 | 1.027121E-01 | -3.097525E-02 | 3.441519E-02 | -1.833207E-02 | 2.908028E-03 | 0 |
| 6 | 0 | 5.51962E-02 | 2.061782E-02 | -1.329832E-02 | 8.279252E-03 | 0 | 0 |
| 10 | 22.5 | -7.584138E-02 | -8.866601E-02 | 5.822607E-02 | -4.587047E-02 | 0 | 0 |
| 11 | 0 | -3.674875E-02 | -4.982746E-02 | 2.066963E-02 | -5.845123E-03 | 7.998377E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.96 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.25377). The
  patent means something else, or the number was misread.
- The field is the one the patent names for the invention as a whole, not next to the table.
