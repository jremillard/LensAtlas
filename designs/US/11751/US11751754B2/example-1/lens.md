# Endoscope objective, 11 elements, 0.97 to 1.11 mm, f/4 to 4.51

- lens: US11751754B2/example-1
- source: US11751754B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 0.97 to 1.11
- f_number: 4 to 4.51
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Objective optical system, image
pickup apparatus, endoscope and endoscope system". It has 11 elements with spherical surfaces only.
The focal length is 0.97 to 1.11 mm at f/4 to 4.51. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 | d21 |
|---|---|---|---|---|---|---|
| 1 | 0.97 | 3.999 | not given | 1.92279 | 0.2105 | -0.05186 |
| 2 | 1.11 | 4.509 | not given | 0.607 | 1.52629 | -0.430967 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.307 | 1.883 / 40.76 | element 1 |
| 2 | 1.3507 | 0.7487 | air |  |
| 3 | -5.3426 | 0.307 | 1.883 / 40.76 | element 2 |
| 4 | 2.1305 | 1.1027 | 1.48749 / 70.23 | element 3 |
| 5 | -2.5097 | 0.3947 | air |  |
| 6 | -7.6146 | 0.3688 | 1.883 / 40.76 | element 4 |
| 7 | 1.7945 | 1.1137 | 1.80518 / 25.42 | element 5 |
| 8 | -4.539 | 0.6058 | air |  |
| 9 | -3.721 | 0.5702 | 1.48749 / 70.23 | element 6 |
| 10 | -2.1761 | d10 | air |  |
| 11 | infinity | 0 | air | stop |
| 12 | 2.4496 | 0.4386 | 1.48749 / 70.23 | element 7 |
| 13 | -3.239 | 0.2807 | 1.74077 / 27.79 | element 8 |
| 14 | infinity | d14 | air |  |
| 15 | 4.5474 | 0.2807 | 1.816 / 46.62 | element 9 |
| 16 | 1.5642 | 0.1986 | air |  |
| 17 | 2.139 | 1.2632 | 1.51742 / 52.43 | element 10 |
| 18 | -1.4887 | 0.2807 | 1.95906 / 17.47 | element 11 |
| 19 | -1.9433 | 0.7334 | air |  |
| 20 | infinity | 5.2193 | 1.63854 / 55.38 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.97 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.11 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
