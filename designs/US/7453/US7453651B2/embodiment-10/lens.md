# Zoom lens, 6 elements, 6.45 to 18.42 mm, f/2.85 to 5.29

- lens: US7453651B2/embodiment-10
- source: US7453651B2
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 18.42
- f_number: 2.85 to 5.29
- half_field_deg: 36.16 to 14.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 6 elements and 6 aspheric surfaces. The focal length is 6.45 to 18.42 mm at f/2.85 to 5.29, with
a half field of 36.16 to 14.01 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.45 | 2.85 | 36.165 | 13.9 | 8.57 | 0.63 | 0.500328 |
| 2 | 10.9 | 3.76 | 22.875 | 6.26 | 9.9 | 2.81 | 0.511632 |
| 3 | 18.42 | 5.29 | 14.005 | 1.73 | 11.84 | 6.45 | 0.529347 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.258 | 0.72 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 5.216 | 2.45 | air | asphere |
| 3 | 9.915 | 1.28 | 1.92286 / 20.88 | element 2 |
| 4 | 17.609 | d4 | air |  |
| 5 | 7.164 | 1.69 | 1.58913 / 61.25 | element 3, asphere |
| 6 | -9.464 | 0.92 | air | asphere |
| 7 | -34.467 | 0.8 | 2.1312 / 24.07 | element 4 |
| 8 | 16.897 | 1.33 | air |  |
| 9 | -14.834 | 1.1 | 1.51742 / 52.15 | element 5 |
| 10 | -5.805 | d10 | air |  |
| 11 | -23.368 | 1.2 | 1.5247 / 56.24 | element 6, asphere |
| 12 | 46.491 | d12 | air | asphere |
| 13 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 14 | infinity | 0.64 | air |  |
| 15 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.33185E-04 | -3.54969E-05 | 1.86155E-06 | -4.76135E-08 | 4.68226E-10 |
| 2 | 0 | -1.60643E-04 | -4.86767E-05 | 4.42639E-07 | 5.19059E-08 | -3.29738E-09 |
| 5 | 0 | -5.93994E-04 | -4.98541E-07 | -1.05538E-06 | 0 | 0 |
| 6 | 0 | 8.2376E-04 | -7.48955E-06 | -4.89696E-07 | 0 | 0 |
| 11 | 0 | -4.54342E-03 | -3.60294E-04 | 4.48171E-05 | -2.46782E-06 | -2.02339E-08 |
| 12 | 0 | -4.59875E-03 | -8.97768E-05 | 1.8736E-05 | -1.15922E-06 | 1.73283E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 10.9 | mm | 0.051 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 18.42 | mm | 0.0737 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the third lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 5, the front of that element.
- The patent prints A12 of surface 12 as -1.73283E-08. With 1.73283e-08 the image of a point is 0.7
  um wide per mm of focal length in place of 14, so the printed number is a misprint. The table has
  the corrected number.
