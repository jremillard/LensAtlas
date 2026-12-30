# Zoom lens, 18 elements, 6.01 to 104.9 mm, f/2.88 to 4.6

- lens: US7489451B2/example-3
- source: US7489451B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.01 to 104.9
- f_number: 2.88 to 4.6
- half_field_deg: 9.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Taking lens system and image
capturing apparatus". It has 18 elements and 6 aspheric surfaces. The focal length is 6.01 to 104.9
mm at f/2.88 to 4.6, with a half field of 9.61 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d23 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.01 | 2.88 | 9.61 | 1 | 26.823 | 3.167 | 3.59 | 1.015002 |
| 2 | 25.16 | 4 | not given | 21.172 | 8.838 | 4.928 | 13.202 | 1.015709 |
| 3 | 104.9 | 4.6 | not given | 34.557 | 1.516 | 29.279 | 4.227 | 1.013212 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.495 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 34.901 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 34.901 | 5.203 | 1.497 / 81.61 | element 3 |
| 4 | -691.228 | 0.1 | air |  |
| 5 | 33.472 | 3.169 | 1.603 / 65.44 | element 4 |
| 6 | 69.607 | d6 | air |  |
| 7 | 53.264 | 1.1 | 1.7725 / 49.77 | element 5, asphere |
| 8 | 7.836 | 6.376 | air |  |
| 9 | -10.227 | 1 | 1.48749 / 70.44 | element 6 |
| 10 | 16.597 | 0.01 | 1.514 / 42.83 | element 7 |
| 11 | 16.597 | 2.192 | 1.84666 / 23.78 | element 8 |
| 12 | 586.276 | d12 | air |  |
| 13 | infinity | 1.8 | air | stop |
| 14 | 9.949 | 3.154 | 1.48749 / 70.44 | element 9 |
| 15 | 244.38 | 0.898 | air |  |
| 16 | 18.859 | 1.972 | 1.7725 / 49.77 | element 10, asphere |
| 17 | 18.032 | 1.551 | air |  |
| 18 | 38.097 | 0.9 | 1.8061 / 33.27 | element 11 |
| 19 | 10 | 0.01 | 1.514 / 42.83 | element 12 |
| 20 | 10 | 3.8 | 1.497 / 81.61 | element 13 |
| 21 | -12.822 | 3.653 | air |  |
| 22 | -10.755 | 1.2 | 1.53048 / 55.72 | element 14, asphere |
| 23 | -21.337 | d23 | air | asphere |
| 24 | 29.771 | 2.065 | 1.58144 / 40.89 | element 15 |
| 25 | -50.21 | 0.01 | 1.514 / 42.83 | element 16 |
| 26 | -50.21 | 0.98 | 1.84666 / 23.78 | element 17 |
| 27 | -303.034 | d27 | air |  |
| 28 | -25.643 | 1.768 | 1.53048 / 55.72 | element 18, asphere |
| 29 | -15.45 | 1 | air | asphere |
| 30 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 4.768254E-05 | 4.7422721E-08 | -1.4909735E-08 | 2.6284016E-10 | -1.6274244E-12 |
| 16 | 0 | -1.4609364E-04 | -6.517604E-07 | -2.6701526E-08 | 6.8837483E-10 | -6.7312545E-12 |
| 22 | 0 | -8.4819509E-05 | 7.0461219E-06 | -2.8021729E-07 | 0 | 0 |
| 23 | 0 | -1.0834851E-04 | 7.9727593E-06 | -4.1135391E-07 | 5.9542428E-09 | -1.595839E-11 |
| 28 | 0 | 5.7113952E-04 | -1.6328764E-06 | -2.1069336E-06 | 7.333709E-08 | 0 |
| 29 | 0 | 9.0842475E-04 | 1.6579325E-05 | -4.3688361E-06 | 1.3256343E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.01 | mm | 0.024 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 25.16 | mm | 0.101 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 104.9 | mm | 0.42 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
