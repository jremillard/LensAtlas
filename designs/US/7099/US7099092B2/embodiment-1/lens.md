# Miniature camera lens, 3 elements, 5.15 mm, f/4

- lens: US7099092B2/embodiment-1
- source: US7099092B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.15
- f_number: 4
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Single focus wide-angle lens". It
has 3 elements and 4 aspheric surfaces. The focal length is 5.15 mm at f/4, with a half field of
32.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.55 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3394 | 1.4 | 1.6583 / 57.3 | element 1 |
| 2 | 13.5166 | 1.1 | air |  |
| 3 | -2.3308 | 1.3 | 1.50869 / 56 | element 2, asphere |
| 4 | -1.023 | 0.1 | air | asphere |
| 5 | 27.3563 | 0.7 | 1.50869 / 56 | element 3, asphere |
| 6 | 1.5147 | 1.82 | air | asphere |
| 7 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.002301 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -16.8678 | 0 | -1.6491E-01 | 0 | 2.7121E-03 | 0 | 5.0444E-03 | 0 |
| 4 | -1.8145 | 0 | -1.948E-02 | 0 | -4.4776E-02 | 0 | 2.6526E-03 | 0 |
| 5 | -1.3226 | -6.4377E-02 | 4.3582E-02 | -8.804E-02 | -4.5759E-03 | 2.2064E-02 | -8.0373E-05 | 1.278E-03 |
| 6 | -1.8302 | -6.4513E-02 | -1.828E-01 | 1.316E-01 | -1.612E-02 | -1.8403E-02 | 8.1821E-03 | -1.0329E-03 |

| surface | A10 |
|---|---|
| 3 | 1.0549E-03 |
| 4 | 2.9618E-03 |
| 5 | -1.5703E-03 |
| 6 | -1.814E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.15 | mm | 0.0206 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
