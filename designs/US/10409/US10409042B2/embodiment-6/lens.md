# Optical disc lens or collimator, 5 elements, 7 mm, f/3.33

- lens: US10409042B2/embodiment-6
- source: US10409042B2
- example: Embodiment 6, in text.md
- type: optical disc lens or collimator
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 3.33
- half_field_deg: 17.21
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by CANON KABUSHIKI KAISHA from the patent "Wide attachment, and
image pickup lens and image pickup apparatus including same". It has 5 elements and 2 aspheric
surfaces. The focal length is 7 mm at f/3.33, with a half field of 17.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10 | 0.7 | 1.497 / 81.6 | element 1, asphere |
| 2 | 4.986 | 3.64 | air | asphere |
| 3 | 17.143 | 1 | 1.497 / 81.6 | element 2 |
| 4 | -10.027 | 4.12 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 2411.199 | 0.5 | 1.92286 / 20.9 | element 3 |
| 7 | 17.07 | 1 | 1.72916 / 54.7 | element 4 |
| 8 | -14.486 | 0.1 | air |  |
| 9 | 17.395 | 1 | 1.72916 / 54.7 | element 5 |
| 10 | -58.599 | 4 | air |  |
| 11 | infinity | 4 | 1.5168 / 64.2 |  |
| 12 | infinity | 5.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 7.18549 | 2.56862E-07 | -6.65098E-11 | 2.26904E-14 | -3.70076E-18 |
| 2 | -0.306469 | -5.26739E-07 | -2.21018E-10 | 5.11199E-14 | -9.38383E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 5.39 | mm | 0.0216 | printed | lens table of Embodiment 6 in text.md |
| ih | image height of the chief ray, magnitude | 17.21 deg | 2 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
