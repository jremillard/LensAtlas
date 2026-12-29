# Zoom lens, 10 elements, 24.7 to 70.3 mm, f/4.6 to 10.1

- lens: US6493142B1/example-2
- source: US6493142B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 70.3
- f_number: 4.6 to 10.1
- half_field_deg: 35 to 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
it". It has 10 elements and 2 aspheric surfaces. The focal length is 24.7 to 70.3 mm at f/4.6 to
10.1, with a half field of 35 to 13.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d17 | d21 |
|---|---|---|---|---|---|
| 1 | 24.7 | 4.6 | 35 | 11.4 | 6.021305 |
| 2 | 50.11 | not given | not given | 3.81 | 32.63869 |
| 3 | 70.3 | 10.1 | 13.8 | 1.69 | 53.786784 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.873 | 1.43 | 1.712995 / 53.8 | element 1 |
| 2 | 386.538 | 0.53 | air |  |
| 3 | -59.048 | 1 | 1.806098 / 41 | element 2 |
| 4 | 311.693 | 0.8 | air |  |
| 5 | -58.688 | 1.4 | 1.834 / 37.2 | element 3 |
| 6 | -31.218 | 0.2 | air |  |
| 7 | -28.619 | 1 | 1.696797 / 55.5 | element 4 |
| 8 | -955.45 | 0.55 | air |  |
| 9 | 70.657 | 1 | 1.72727 / 40.6 | element 5 |
| 10 | 51.724 | 0.61 | air | asphere |
| 11 | -81.435 | 3.4 | 1.51633 / 64.2 | element 6 |
| 12 | -6.896 | 1.42 | 1.799516 / 42.2 | element 7 |
| 13 | -12.249 | 1.08 | air |  |
| 14 | -52.209 | 2.3 | 1.48749 / 70.2 | element 8 |
| 15 | -9.337 | 0.5 | air |  |
| 16 | infinity | 0.1 | air | stop |
| 17 | infinity | d17 | air |  |
| 18 | -40.2 | 2.3 | 1.72782 / 40.6 | element 9 |
| 19 | -17.938 | 3.1 | air | asphere |
| 20 | -9.016 | 1.7 | 1.804 / 46.6 | element 10 |
| 21 | -76.462 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 3.58997 | 2.649E-04 | 2.89768E-06 | 6.54929E-08 | 1.66938E-09 |
| 19 | 3.58997 | -1.00585E-05 | 6.26019E-07 | -2.52009E-08 | 3.8187E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50.11 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 70.3 | mm | 0.281 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
