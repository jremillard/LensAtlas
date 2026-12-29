# Zoom lens, 7 elements, 1 to 3.02 mm, f/2.76 to 4.8

- lens: US6771431B2/example-4
- source: US6771431B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.02
- f_number: 2.76 to 4.8
- half_field_deg: 31.45 to 11.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera equipped with zoom
lens". It has 7 elements and 2 aspheric surfaces. The focal length is 1 to 3.02 mm at f/2.76 to 4.8,
with a half field of 31.45 to 11.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.76 | 31.45 | 3.05 | 0.74 | 0.73 | 0.203201 |
| 2 | 2.13 | not given | not given | 0.8 | 2.3 | 0.59 | 0.216802 |
| 3 | 3.02 | 4.8 | 11.45 | 0.21 | 3.44 | 0.49 | 0.222783 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.057 | 0.29 | 1.80238 / 40.7 | element 1 |
| 2 | 0.967 | 0.34 | air | asphere |
| 3 | 1.809 | 0.38 | 1.84666 / 23.9 | element 2 |
| 4 | 6.158 | d4 | air |  |
| 5 | 0.883 | 0.4 | 1.74013 / 49.2 | element 3, asphere |
| 6 | 2.228 | 0.11 | 1.647689 / 33.8 | element 4 |
| 7 | 0.757 | 0.29 | air |  |
| 8 | infinity | 0.09 | air | stop |
| 9 | 1.966 | 0.09 | 1.84666 / 23.9 | element 5 |
| 10 | 1.101 | 0.33 | 1.603112 / 60.6 | element 6 |
| 11 | -3.172 | d11 | air |  |
| 12 | 2.504 | 0.27 | 1.48749 / 70.2 | element 7 |
| 13 | -14.081 | d13 | air |  |
| 14 | infinity | 0.37 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.93649 | 1.63156E-01 | -6.26538E-02 | 2.90381E-02 | -7.44152E-03 |
| 5 | -0.116109 | -4.82655E-02 | -2.15781E-02 | -8.13904E-02 | 1.42574E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 2.13 | mm | 0.00852 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 3.02 | mm | 0.0121 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
