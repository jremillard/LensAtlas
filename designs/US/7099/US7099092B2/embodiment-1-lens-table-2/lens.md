# Miniature camera lens, 3 elements, 5.19 mm, f/4

- lens: US7099092B2/embodiment-1-lens-table-2
- source: US7099092B2
- example: Embodiment 1 lens table 2, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.19
- f_number: 4
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Single focus wide-angle lens". It
has 3 elements and 4 aspheric surfaces. The focal length is 5.19 mm at f/4, with a half field of
32.6 degrees.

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
- Half field: 32.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.574 | 1.4 | 1.713 / 53.9 | element 1 |
| 2 | 13.004 | 1.1 | air |  |
| 3 | -2.4725 | 1.3 | 1.50869 / 56 | element 2, asphere |
| 4 | -1.0202 | 0.1 | air | asphere |
| 5 | -51.7886 | 0.7 | 1.50869 / 56 | element 3, asphere |
| 6 | 1.6454 | 1.86 | air | asphere |
| 7 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.018165 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -19.0304 | 0 | -1.655E-01 | 0 | 6.3197E-03 | 0 | 4.5407E-03 | 0 |
| 4 | -1.705 | 0 | -1.8965E-02 | 0 | -4.7E-02 | 0 | 3.0359E-03 | 0 |
| 5 | -1.3226 | -6.0937E-02 | 3.472E-02 | -9.2292E-02 | -3.3102E-03 | 2.4522E-02 | 1.6054E-04 | 9.9774E-04 |
| 6 | -1.7561 | -5.4837E-02 | -1.9481E-01 | 1.32E-01 | -1.4537E-02 | -1.8179E-02 | 7.9283E-03 | -1.0772E-03 |

| surface | A10 |
|---|---|
| 3 | 9.546E-04 |
| 4 | 3.2408E-03 |
| 5 | -1.7452E-03 |
| 6 | 3.8945E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.19 | mm | 0.0208 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
