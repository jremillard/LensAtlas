# Camera lens, 6 elements, 3.8 to 13.8 mm, f/2.5 to 5.1

- lens: US6985300B2/embodiment-2
- source: US6985300B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.8 to 13.8
- f_number: 2.5 to 5.1
- half_field_deg: 43.15 to 13.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Wide-angle zoom lens". It has 6 elements and 6
aspheric surfaces. The focal length is 3.8 to 13.8 mm at f/2.5 to 5.1, with a half field of 43.15 to
13.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.8 | 2.5 | 43.15 | 16.93 | 4.3 | -0.505389 |
| 2 | 8.8 | not given | not given | 5.79 | 12.2 | -1.516666 |
| 3 | 13.8 | 5.1 | 13.4 | 2.78 | 20 | -3.161875 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 513.0309 | 1.5 | 1.75512 / 45.6 | element 1, asphere |
| 2 | 4.8999 | 3.5 | air | asphere |
| 3 | 9.4145 | 2.43 | 1.92286 / 18.9 | element 2 |
| 4 | 14.4962 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 5.8771 | 4 | 1.72916 / 54.7 | element 3 |
| 7 | -15.8019 | 0.64 | 1.84666 / 23.8 | element 4 |
| 8 | 8.467 | 0.1 | air |  |
| 9 | 6.3737 | 2.44 | 1.68893 / 31.1 | element 5, asphere |
| 10 | 12.8352 | d10 | air | asphere |
| 11 | 15.8473 | 2 | 1.50869 / 56 | element 6, asphere |
| 12 | -20.591 | 3.18 | air | asphere |
| 13 | infinity | 1 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.5605 | 2.6931E-04 | 1.2997E-03 | -3.9174E-04 | -1.7815E-05 | 2.6181E-05 | -4.9114E-06 | 3.9249E-07 |
| 2 | -2.8816 | -1.8055E-04 | 4.7445E-03 | -9.0074E-04 | -9.2402E-06 | 2.3146E-05 | 1.4186E-07 | -6.4828E-07 |
| 9 | -5.4732 | 0 | 2.2056E-03 | 0 | -1.0581E-04 | 0 | 1.5167E-06 | 0 |
| 10 | -1.4569 | 0 | 2.3791E-03 | 0 | 6.9893E-05 | 0 | -9.4182E-08 | 0 |
| 11 | -0.24913 | 1.0995E-03 | 7.0219E-04 | -6.8719E-05 | 7.3954E-05 | 3.8732E-07 | -7.7511E-07 | -3.6338E-08 |
| 12 | -1.14792 | 3.2421E-03 | 1.8728E-04 | 3.1202E-04 | 5.8212E-06 | -5.0583E-07 | 2.1759E-06 | 5.586E-08 |

| surface | A10 |
|---|---|
| 1 | -1.1917E-08 |
| 2 | 5.3255E-08 |
| 9 | -3.3931E-07 |
| 10 | -2.4363E-07 |
| 11 | 3.8138E-08 |
| 12 | -3.1127E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 13.8 | mm | 0.0552 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 3.90312), `f_2`
  (calculated 9.28675), `f_3` (calculated 15.3714). The patent means something else, or the number
  was misread.
