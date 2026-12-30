# Endoscope objective, 11 elements, 0.93 to 1.05 mm, f/4 to 4.45

- lens: US11751754B2/example-2
- source: US11751754B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 0.93 to 1.05
- f_number: 4 to 4.45
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Objective optical system, image
pickup apparatus, endoscope and endoscope system". It has 11 elements with spherical surfaces only.
The focal length is 0.93 to 1.05 mm at f/4 to 4.45. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 | d21 |
|---|---|---|---|---|---|---|
| 1 | 0.93 | 3.998 | not given | 1.53814 | 0.184 | -0.046185 |
| 2 | 1.05 | 4.454 | not given | 0.2235 | 1.49864 | -0.405361 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3067 | 1.883 / 40.76 | element 1 |
| 2 | 1.2846 | 0.4908 | air |  |
| 3 | infinity | 0.3067 | 1.883 / 40.76 | element 2 |
| 4 | 2.8066 | 0.7535 | air |  |
| 5 | -6.0044 | 0.2461 | 1.883 / 40.76 | element 3 |
| 6 | 2.0069 | 0.829 | 1.80518 / 25.42 | element 4 |
| 7 | -3.0353 | 1.25 | air |  |
| 8 | -7.3199 | 0.5043 | 1.48749 / 70.23 | element 5 |
| 9 | -1.9686 | 0.2805 | 1.755 / 52.32 | element 6 |
| 10 | -2.3069 | d10 | air |  |
| 11 | 2.5702 | 0.4382 | 1.48749 / 70.23 | element 7 |
| 12 | -3.62 | 0.2805 | 1.74077 / 27.79 | element 8 |
| 13 | infinity | 0.0222 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 3.7407 | 0.2805 | 1.883 / 40.76 | element 9 |
| 16 | 1.6285 | 0.2 | air |  |
| 17 | 2.2311 | 0.9938 | 1.51742 / 52.43 | element 10 |
| 18 | -1.8819 | 0.2805 | 1.95906 / 17.47 | element 11 |
| 19 | -2.327 | 0.7326 | air |  |
| 20 | infinity | 5.2147 | 1.63854 / 55.38 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.93 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 1.05 | mm | 0.006 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
