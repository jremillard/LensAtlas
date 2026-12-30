# Zoom lens, 6 elements, 3.288 to 8.966 mm, f/2.88 to 5.06

- lens: US8472125B2/example-9
- source: US8472125B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.288 to 8.966
- f_number: 2.88 to 5.06
- half_field_deg: 48.84 to 24.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable power optical system, imaging
device, and digital device". It has 6 elements and 8 aspheric surfaces. The focal length is 3.288 to
8.966 mm at f/2.88 to 5.06, with a half field of 48.84 to 24.42 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2395 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d13 |
|---|---|---|---|---|---|---|
| 1 | 3.288 | 2.88 | 48.841 | 4.921 | 0.457 | 0.152 |
| 2 | 6.402 | 4.235 | 24.4205 | 1.971 | 0.751 | 2.783 |
| 3 | 8.966 | 5.059 | 24.4205 | 0.673 | 1.387 | 3.434 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.692 | 0.7 | 1.74329 / 49.32 | element 1, asphere |
| 2 | 2.6464 | d2 | air | asphere |
| 3 | 2.9569 | 1.8157 | 1.58912 / 61.24 | element 2, asphere |
| 4 | -11.1753 | 0.8411 | air | asphere |
| 5 | 5 | 0.479 | air |  |
| 6 | 25.3599 | 1.4623 | 1.59201 / 67.02 | element 3, asphere |
| 7 | -2.73 | d7 | air | asphere |
| 8 | -2.467 | 0.6 | 2.0017 / 20.59 | element 4 |
| 9 | -5.6445 | 0.8505 | air |  |
| 10 | -2.7456 | 0.6 | 2.0017 / 20.59 | element 5 |
| 11 | -5.0974 | 0.5894 | air |  |
| 12 | 9.422 | 1.7149 | 1.81467 / 22.41 | element 6, asphere |
| 13 | -32.859 | d13 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.7457E-03 | -1.90865E-04 | -4.99066E-06 | 3.62306E-07 |
| 2 | 0 | 4.80252E-03 | -1.31168E-04 | 2.44871E-04 | -4.94571E-05 |
| 3 | 0 | -3.43021E-03 | 1.81093E-04 | -5.2713E-05 | -1.36913E-05 |
| 4 | 0 | 1.93611E-03 | 2.12138E-04 | -2.7016E-04 | 2.923E-05 |
| 6 | 0 | -1.28537E-02 | -1.4509E-02 | 9.62833E-03 | -5.73414E-03 |
| 7 | 0 | -1E-02 | -4.82247E-03 | 1.48349E-03 | -7.13851E-04 |
| 12 | 0 | -4.43387E-03 | 5.52296E-05 | -1.0967E-05 | -1.12433E-06 |
| 13 | 0 | -1.87455E-03 | -1.267E-04 | 9.86027E-06 | -1.04734E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.288 | mm | 0.0132 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.649 | mm | 0.006 | printed | lens table of Example 9 in text.md |
| ih_1 | image height of the chief ray, magnitude | 48.841 deg, position 1 | 3.57 | mm | 0.0714 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 6.402 | mm | 0.0256 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 8.966 | mm | 0.0359 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
