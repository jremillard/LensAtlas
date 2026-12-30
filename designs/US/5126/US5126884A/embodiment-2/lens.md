# Zoom lens, 11 elements, 28.8 to 58.5 mm

- lens: US5126884A/embodiment-2
- source: US5126884A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 58.5
- f_number: not given
- half_field_deg: 36.1 to 20.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 11 elements
with spherical surfaces only. The focal length is 28.8 to 58.5 mm, with a half field of 36.1 to 20.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d20 |
|---|---|---|---|---|---|
| 1 | 28.7998 | not given | 36.1 | 8.1989 | 9.082668 |
| 2 | 43.9999 | not given | not given | 3.7922 | 24.839306 |
| 3 | 58.5001 | not given | 20.3 | 1.7236 | 39.87024 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.166 | 1.5 | 1.79668 / 45.4 | element 1 |
| 2 | 12.395 | 2.8 | air |  |
| 3 | 18.885 | 4.8 | 1.65128 / 38.2 | element 2 |
| 4 | -106.837 | 2.5 | air |  |
| 5 | -20.651 | 4.2 | 1.79631 / 40.9 | element 3 |
| 6 | -27.033 | 1.3 | air |  |
| 7 | 58.849 | 1 | 1.79631 / 40.9 | element 4 |
| 8 | 10.254 | 5.2 | 1.58267 / 46.5 | element 5 |
| 9 | -69.455 | 1.2 | air |  |
| 10 | 50.257 | 4.6 | 1.50137 / 56.5 | element 6 |
| 11 | -8.928 | 2 | 1.80518 / 25.4 | element 7 |
| 12 | -13.158 | 2.28 | air |  |
| 13 | -36.427 | 1.2 | 1.53172 / 49.1 | element 8 |
| 14 | -24.236 | d14 | air |  |
| 15 | -51.853 | 3.3 | 1.79668 / 45.4 | element 9 |
| 16 | -16.42 | 1.4 | air |  |
| 17 | -15.631 | 2.3 | 1.7335 / 51.1 | element 10 |
| 18 | -179.827 | 4 | air |  |
| 19 | -12.43 | 1 | 1.7335 / 51.1 | element 11 |
| 20 | -47.047 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7998 | mm | 0.115 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.0778 | mm | 0.0363 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 43.9999 | mm | 0.176 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.8178 | mm | 0.0993 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 58.5001 | mm | 0.234 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.8331 | mm | 0.159 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 2 is printed as 12.895 and taken as 12.395. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
- Stop: the text puts it between surfaces 12 and 13, but does not print the distance.
