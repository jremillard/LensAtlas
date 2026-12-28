# Projection lens, 12 elements, 36.75 to 43.75 mm

- lens: US6633436B2/embodiment-1
- source: US6633436B2
- example: Embodiment 1 in text.md
- type: projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.75 to 43.75
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Optical system, projection optical
system, image projection apparatus having it, and image pickup apparatus". It has 12 elements with
spherical surfaces only. The focal length is 36.75 to 43.75 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d16 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 36.75 | not given | not given | 10.14 | 9.48 | 1.21 | 10.99 | 0.64 | 1.0758 |
| 2 | 40.26 | not given | not given | 6.22 | 9.57 | 2.57 | 10 | 4.1 | 1.0529 |
| 3 | 43.75 | not given | not given | 3.12 | 9.71 | 3.88 | 8.71 | 7.04 | 1.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.009 | 3.7 | 1.69948 / 55.5 | element 1 |
| 2 | -150.157 | 0.19 | air |  |
| 3 | 88.754 | 1.6 | 1.4983 / 81.5 | element 2 |
| 4 | 24.376 | 7.9 | air |  |
| 5 | -39.809 | 1.41 | 1.62479 / 53.2 | element 3 |
| 6 | -395.586 | d6 | air |  |
| 7 | -78.55 | 2.03 | 1.88761 / 40.8 | element 4 |
| 8 | -44.689 | 0.19 | air |  |
| 9 | 45.662 | 3.88 | 1.83876 / 37.2 | element 5 |
| 10 | -125.463 | 0.91 | air |  |
| 11 | -52.983 | 1.22 | 1.64373 / 34.5 | element 6 |
| 12 | 362.465 | d12 | air |  |
| 13 | 50.177 | 4.01 | 1.60524 / 60.6 | element 7 |
| 14 | -52.478 | d14 | air | stop |
| 15 | -685.927 | 0.96 | 1.60678 / 38 | element 8 |
| 16 | 26.337 | d16 | air |  |
| 17 | -17.123 | 1.54 | 1.70384 / 30.1 | element 9 |
| 18 | 156.935 | 9.08 | 1.4983 / 81.5 | element 10 |
| 19 | -23.029 | 0.19 | air |  |
| 20 | -138.128 | 4.76 | 1.6612 / 50.9 | element 11 |
| 21 | -38.693 | d21 | air |  |
| 22 | 71.912 | 6.66 | 1.72333 / 46 | element 12 |
| 23 | -114.881 | 15.36 | air |  |
| 24 | infinity | 37.46 | 1.51805 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.75 | mm | 0.147 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 40.26 | mm | 0.161 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 43.75 | mm | 0.175 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06633436-1.zmx` from the page [projectors](https://www.lens-designs.com/projectors) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `f_1` (calculated 36.5342), `f_3`
  (calculated 43.5743). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
