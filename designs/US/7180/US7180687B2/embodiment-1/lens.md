# Miniature camera lens, 3 elements, 4.61 mm, f/4

- lens: US7180687B2/embodiment-1
- source: US7180687B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.61
- f_number: 4
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujinon Corp. from the patent "Single focus wide-angle lens". It has 3
elements and 4 aspheric surfaces. The focal length is 4.61 mm at f/4, with a half field of 35.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.45 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.9426 | 1.5 | 1.755 / 52.3 | element 1 |
| 2 | 12.3796 | 0.9 | air |  |
| 3 | -2.4009 | 1.3 | 1.50869 / 56 | element 2, asphere |
| 4 | -1.3816 | 0.1 | air | asphere |
| 5 | 2.8112 | 0.75 | 1.50869 / 56 | element 3, asphere |
| 6 | 1.5705 | 1.78 | air | asphere |
| 7 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.018351 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -21.3341 | 0 | -1.5402E-01 | 0 | 1.2227E-02 | 0 | 1.5459E-03 | 0 |
| 4 | -5.2501 | 0 | -1.2598E-01 | 0 | 8.3915E-03 | 0 | -6.9724E-04 | 0 |
| 5 | -1.3226 | 3.8334E-02 | -7.387E-02 | -9.8368E-03 | -1.1375E-02 | 9.6096E-03 | -4.82E-04 | 2.7109E-03 |
| 6 | -0.912636 | 2.3908E-02 | -1.7334E-01 | 7.2578E-02 | -9.4077E-04 | -1.3384E-02 | 5.9379E-03 | -7.8053E-04 |

| surface | A10 |
|---|---|
| 3 | 5.7028E-04 |
| 4 | -8.6252E-05 |
| 5 | -1.3076E-03 |
| 6 | -3.8229E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.61 | mm | 0.0184 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
