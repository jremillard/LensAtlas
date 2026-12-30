# Telephoto lens with a diffractive surface, 293.5 mm, f/2.91

- lens: US8542447B2/example-2
- source: US8542447B2
- example: Numerical Example 2, in text.md
- type: camera lens, telephoto
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.5
- f_number: 2.91
- half_field_deg: 4.22
- wavelength_um: 0.5876
- reading: AI

## Description

A long camera lens by Canon. A diffractive surface between two elements takes away part of the color
error, so the lens can be short and light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.257 | 18.49 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 479.585 | 67 | air |  |
| 3 | -1230.935 | 2.8 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 152.595 | 1.5 | 1.63555 / 22.7 | element 3 |
| 5 | 214.663 | 4.89 | 1.51742 / 52.4 | diffractive, element 4 |
| 6 | 650.827 | 30.05 | air |  |
| 7 | 85.844 | 5 | 1.57135 / 53.0 | element 5, asphere |
| 8 | 213.266 | 11.06 | air |  |
| 9 | infinity | 8.51 | air | stop |
| 10 | 291.471 | 1.8 | 1.84666 / 23.8 | element 6 |
| 11 | 41.386 | 6.23 | 1.72000 / 50.2 | element 7 |
| 12 | -432.721 | 0.95 | air |  |
| 13 | 182.284 | 4.25 | 1.84666 / 23.8 | element 8 |
| 14 | -70.642 | 1.65 | 1.60311 / 60.6 | element 9 |
| 15 | 46.279 | 5.54 | air |  |
| 16 | -63.47 | 1.6 | 1.77250 / 49.6 | element 10 |
| 17 | 83.612 | 2.82 | air |  |
| 18 | infinity | 5.16 | air | flare stop |
| 19 | 149.49 | 9.3 | 1.61340 / 44.3 | element 11 |
| 20 | -53.659 | 2 | 1.59282 / 68.6 | element 12 |
| 21 | -125.077 | 3.18 | air |  |
| 22 | 124.989 | 5.22 | 1.61772 / 49.8 | element 13, asphere |
| 23 | -202.204 | 8 | air |  |
| 24 | infinity | 2 | 1.51633 / 64.1 | filter |
| 25 | infinity | 65.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.3314 | 3.05055E-07 | 8.38719E-12 | 7.73582E-15 | -2.61414E-18 | 6.08616E-22 | -4.38169E-26 |
| 3 | 706.927 | -4.30619E-07 | 5.1736E-11 | -2.9091E-13 | 4.28669E-16 | -3.04311E-19 | 8.60493E-23 |
| 7 | 4.86641 | -9.16281E-07 | -1.94715E-10 | -6.5081E-13 | 0 | 0 | 0 |
| 22 | 4.4635 | -2.61816E-07 | 9.35868E-11 | -1.36162E-13 | 0 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 5 | -9.42827E-05 | -1.37064E-08 | 5.28315E-11 | -8.88149E-14 | 4.19535E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.5 | mm | 1.17 | printed | lens table of Numerical Example 2 |
| bf | paraxial image distance from the last surface |  | 65.07 | mm | 0.26 | printed | Numerical Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
