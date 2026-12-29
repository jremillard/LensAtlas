# Miniature camera lens, 3 elements, 3.93 mm, f/4

- lens: US6930841B2/embodiment-1
- source: US6930841B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: 4
- half_field_deg: 33.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Single focus lens". It has 3
elements and 4 aspheric surfaces. The focal length is 3.93 mm at f/4, with a half field of 33.35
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
- Stop: 0.475 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9263 | 1.3 | 1.48749 / 70.4 | element 1 |
| 2 | 27.7528 | 0.95 | air |  |
| 3 | -1.3101 | 0.9 | 1.50869 / 56 | element 2, asphere |
| 4 | -1.3128 | 0.1 | air | asphere |
| 5 | 1.928 | 0.85 | 1.50869 / 56 | element 3, asphere |
| 6 | 2.198 | 1.71 | air | asphere |
| 7 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 8 | infinity | -0.004158 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -6.4807 | 0 | -2.8445E-01 | 0 | 1.1775E-01 | 0 | 7.5968E-03 | 0 |
| 4 | -2.7374 | 0 | -1.8745E-01 | 0 | 1.0618E-01 | 0 | -6.2715E-02 | 0 |
| 5 | -9.4898 | 3.7926E-03 | 2.8421E-02 | -2.8333E-02 | -1.232E-03 | 1.1369E-02 | 1E-04 | -3.1926E-03 |
| 6 | -1.9217 | 4.3276E-02 | -1.3535E-01 | 2.6563E-02 | 3.7721E-02 | -1.4707E-02 | -7.2E-03 | 5.8518E-03 |

| surface | A10 |
|---|---|
| 3 | 5.8657E-03 |
| 4 | 1.7418E-02 |
| 5 | 7.6681E-04 |
| 6 | -1.087E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the first and the second lens.
