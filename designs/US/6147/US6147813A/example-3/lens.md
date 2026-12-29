# Telephoto lens, 3 elements, 26 to 48.88 mm, f/6.25 to 11.75

- lens: US6147813A/example-3
- source: US6147813A
- example: Example 3, in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, conic, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26 to 48.88
- f_number: 6.25 to 11.75
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens". It has 3 elements and 5
aspheric surfaces. The focal length is 26 to 48.88 mm at f/6.25 to 11.75. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 26 | 6.25 | not given | 19.7362 | 5.125216 |
| 2 | 36.4 | 8.75 | not given | 14.2619 | 17.020977 |
| 3 | 48.88 | 11.75 | not given | 10.7677 | 31.295713 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.4866 | 1.52301 | 1.776099 / 33.859 | element 1, conic |
| 2 | 1000 | 0.995683 | air | conic |
| 3 | 63.3212 | 3 | 1.5168 / 64.2 | element 2, conic |
| 4 | -6.92786 | d4 | air | conic |
| 5 | -12.5532 | 1 | 1.642041 / 60.3 | element 3 |
| 6 | -71.5476 | d6 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.403018 | -5.81227E-04 | 4.00968E-05 | -4.19346E-07 | -2.82534E-08 |
| 2 | -30 | -2.66642E-04 | 7.39178E-05 | 1.06483E-06 | -9.45604E-09 |
| 3 | -20 | -4.36215E-04 | 2.99602E-05 | 2.92548E-06 | -1.24737E-07 |
| 4 | 0.045604 | -1.74575E-04 | -6.87441E-06 | 8.37282E-07 | -4.24955E-08 |
| 6 | -32.72678 | 1.124E-05 | -4.77644E-08 | -7.16616E-10 | 3.40947E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26 | mm | 0.104 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 36.4 | mm | 0.146 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 48.88 | mm | 0.196 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the first term of the asphere as a Y², which is a misprint for a Y⁴.
