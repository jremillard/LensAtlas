# Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.65

- lens: US5283693A/embodiment-14
- source: US5283693A
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.6 to 5.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 4
elements and 6 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 5.65. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 36 | 4.6 | not given | 19.988 | 47.882272 |
| 2 | 49.5 | 5.2 | not given | 11.022 | 59.010316 |
| 3 | 68 | 5.65 | not given | 4.5 | 74.299237 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 333.414 | 1.5 | 1.7545 / 51.57 | element 1, asphere |
| 2 | 17.948 | 4.796 | air |  |
| 3 | -231.693 | 4.244 | 1.75 / 25.14 | element 2, asphere |
| 4 | -56.618 | d4 | air | asphere |
| 5 | 15.212 | 5.1 | 1.5817 / 69.75 | element 3, asphere |
| 6 | -195.704 | 4.554 | air |  |
| 7 | 676.004 | 4.843 | 1.8335 / 21 | element 4, asphere |
| 8 | 49.752 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4.8761E-05 | -1.5305E-07 | 4.5908E-09 | -3.4295E-11 | 2.1624E-13 |
| 3 | 0 | -1.7569E-04 | -5.9719E-07 | -7.9896E-09 | -9.6881E-11 | -5.3336E-13 |
| 4 | 0 | -1.291E-04 | -1.3775E-07 | -5.8539E-09 | 1.0359E-11 | 1.0473E-13 |
| 5 | 0 | -1.5664E-05 | 1.0003E-07 | -3.3605E-09 | 2.9786E-11 | -8.3124E-14 |
| 7 | 0 | 4.4362E-05 | -1.3619E-07 | 6.9744E-10 | 3.6316E-12 | -2.5001E-13 |
| 8 | 0 | 1.1504E-04 | 2.4271E-07 | 2.5414E-09 | -8.1397E-14 | -1.0403E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 7, A12. The table gives -2.5001E-14, and this file uses -2.5001E-13
  (another power of ten). Of all changes of one number it makes the picture sharpest: the blur on
  the axis is about 17 times smaller, and over the field 1.5 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
