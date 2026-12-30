# Miniature camera lens, 3 elements, 4.69 mm, f/4

- lens: US7180687B2/embodiment-1-lens-table-2
- source: US7180687B2
- example: Embodiment 1 lens table 2, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.69
- f_number: 4
- half_field_deg: 35.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujinon Corp. from the patent "Single focus wide-angle lens". It has 3
elements and 4 aspheric surfaces. The focal length is 4.69 mm at f/4, with a half field of 35.45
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
- Half field: 35.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8987 | 1.6 | 1.713 / 53.9 | element 1 |
| 2 | 14.3176 | 0.9 | air |  |
| 3 | -2.3376 | 1.3 | 1.50869 / 56 | element 2, asphere |
| 4 | -1.3881 | 0.1 | air | asphere |
| 5 | 2.9505 | 0.8 | 1.50869 / 56 | element 3, asphere |
| 6 | 1.6148 | 1.78 | air | asphere |
| 7 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 8 | infinity | -0.002254 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -21.3441 | 0 | -1.5404E-01 | 0 | 1.2225E-02 | 0 | 1.5458E-03 | 0 |
| 4 | -5.2433 | 0 | -1.2549E-01 | 0 | 8.4205E-03 | 0 | -6.9704E-04 | 0 |
| 5 | -1.3226 | 3.7477E-02 | -7.4257E-02 | -1.0112E-02 | -1.1407E-02 | 9.6054E-03 | -4.8564E-04 | 2.71525E-03 |
| 6 | -0.8845 | 2.4171E-02 | -1.7325E-01 | 7.2439E-02 | -1.0093E-03 | -1.3495E-02 | 5.9329E-03 | -7.8251E-04 |

| surface | A10 |
|---|---|
| 3 | 5.7028E-04 |
| 4 | -8.6342E-05 |
| 5 | -1.307E-03 |
| 6 | -3.2726E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.69 | mm | 0.0188 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
