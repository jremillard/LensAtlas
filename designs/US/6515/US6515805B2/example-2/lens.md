# Zoom lens, 3 elements, 1.7 to 3.2 mm, f/3.1 to 4.1

- lens: US6515805B2/example-2
- source: US6515805B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.7 to 3.2
- f_number: 3.1 to 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 3 elements and 5
aspheric surfaces. The focal length is 1.7 to 3.2 mm at f/3.1 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 1.7 | 3.1 | not given | 3.291 | 0.8 | 1.300577 |
| 2 | 2.5 | 3.6 | not given | 1.655 | 1.465 | 1.300044 |
| 3 | 3.2 | 4.1 | not given | 0.8 | 2.125 | 1.300136 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.843 | 0.8 | 1.522 / 52.2 | element 1, asphere |
| 2 | 2 | d2 | air | asphere |
| 3 | 2.298 | 1.741 | 1.84666 / 23.82 | element 2, asphere |
| 4 | 1.6 | 0.168 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 1.6 | 1.4 | 1.58913 / 61.25 | element 3, asphere |
| 7 | -2.488 | d7 | air | asphere |
| 8 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 9 | infinity | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.7282E-03 | -1.2098E-03 | -8.6144E-05 | 9.4067E-06 |
| 2 | 0 | 2.5673E-04 | 1.9207E-02 | -6.4417E-03 | 0 |
| 3 | 0 | -2.065E-03 | -2.7673E-02 | 2.3767E-02 | 0 |
| 6 | 0 | -7.6423E-02 | 4.0252E-01 | -5.9172E-01 | 0 |
| 7 | -0.42704 | 1.4827E-02 | 1.0521E-01 | -6.9664E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.7 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 2.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 3.2 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
