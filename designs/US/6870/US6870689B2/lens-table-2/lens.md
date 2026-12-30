# Zoom projection lens, 10 elements, 26.05 to 32.45 mm

- lens: US6870689B2/lens-table-2
- source: US6870689B2
- example: Lens table 2, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 26.05 to 32.45
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Nittoh Kogaku K.K. from the patent "Projection zoom lens system and
projector". It has 10 elements and 4 aspheric surfaces. The focal length is 26.05 to 32.45 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d6 | d8 | d14 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 26.05 | not given | not given | 13.58 | 8.67 | 1 | 34 | 0.047852 |
| 2 | 29.25 | not given | not given | 12.66 | 4.76 | 3.26 | 36.57 | 0.041902 |
| 3 | 32.45 | not given | not given | 12.25 | 0.8 | 5.71 | 38.49 | 0.023427 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.098 | 3.1 | 1.81031 / 40.73 | element 1 |
| 2 | 134.757 | 0.19 | air |  |
| 3 | 64.328 | 1.9 | 1.73201 / 54.67 | element 2, asphere |
| 4 | 21.111 | 7.65 | air | asphere |
| 5 | -401.365 | 1.5 | 1.68051 / 55.52 | element 3 |
| 6 | 29.125 | d6 | air |  |
| 7 | 121.218 | 3.45 | 1.83874 / 37.34 | element 4 |
| 8 | -136.618 | d8 | air |  |
| 9 | 33.545 | 6.4 | 1.81031 / 40.73 | element 5 |
| 10 | -128.559 | 7.91 | air |  |
| 11 | -33.122 | 1.2 | 1.76785 / 26.61 | element 6 |
| 12 | 32.923 | 6.1 | air |  |
| 13 | 67.256 | 5.4 | 1.77582 / 49.62 | element 7 |
| 14 | -30.515 | d14 | air |  |
| 15 | 34.694 | 4.35 | 1.74651 / 49.33 | element 8, asphere |
| 16 | -218.962 | 0.48 | air | asphere |
| 17 | -1244.584 | 1.2 | 1.70386 / 30.05 | element 9 |
| 18 | 22.582 | d18 | air |  |
| 19 | 30 | 14 | 1.51852 / 64.2 | element 10 |
| 20 | -120 | 4.88 | air |  |
| 21 | infinity | 3 | 1.48897 / 70.44 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.1677E-06 | -8.707E-09 | 1.5563E-11 | -9.508E-15 |
| 4 | 0 | 4.1576E-07 | -1.7513E-08 | 6.1085E-12 | -5.5556E-14 |
| 15 | 0 | -9.01E-06 | -8.5555E-09 | -7.2886E-10 | -4.6879E-13 |
| 16 | 0 | -3.4934E-06 | 2.8671E-08 | -1.5456E-09 | 4.2795E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.05 | mm | 0.104 | printed | lens table of Lens table 2 in text.md |
| f_2 | focal length | position 2 | 29.25 | mm | 0.117 | printed | lens table of Lens table 2 in text.md |
| f_3 | focal length | position 3 | 32.45 | mm | 0.13 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object: the text says that the values are for a screen 2 m away. The image then lies at the last
  surface of the table, the end of the cover glass.
