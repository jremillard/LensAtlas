# Miniature camera lens, 3 elements, 3.61 mm, f/3.5

- lens: US6804067B2/embodiment-2
- source: US6804067B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.61
- f_number: 3.5
- half_field_deg: 31.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Single focus lens". It has
3 elements and 4 aspheric surfaces. The focal length is 3.61 mm at f/3.5, with a half field of 31.45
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
- Stop: 0.425 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.3062 | 1.3 | 1.84666 / 23.9 | element 1 |
| 2 | infinity | 0.85 | air |  |
| 3 | -1.2582 | 1.1 | 1.4902 / 57.5 | element 2, asphere |
| 4 | -1.45 | 0.1 | air | asphere |
| 5 | 1.7601 | 1.05 | 1.4902 / 57.5 | element 3, asphere |
| 6 | 2.1392 | 1.33 | air | asphere |
| 7 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.004685 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -3.6226 | -1.3996E-01 | -9.4869E-03 | -1.2856E-02 | 9.5261E-05 |
| 4 | -0.07456 | -2.9794E-02 | 2.2019E-02 | -9.0574E-03 | 2.6547E-03 |
| 5 | -5.9375 | 1.8519E-02 | -1.9904E-02 | 3.5493E-03 | -9.0872E-04 |
| 6 | -2.6449 | -2.598E-02 | 9.5365E-04 | -2.6259E-03 | 3.4476E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.61 | mm | 0.0144 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the first and the second lens.
