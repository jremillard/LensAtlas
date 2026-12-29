# Zoom lens, 12 elements, 1 to 16.1 mm, f/1.65 to 2.67

- lens: US6226130B1/example-4
- source: US6226130B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 16.1
- f_number: 1.65 to 2.67
- half_field_deg: 29.5 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 2 aspheric
surfaces. The focal length is 1 to 16.1 mm at f/1.65 to 2.67, with a half field of 29.5 to 2
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 29.5 | 0.16 | 7.01 | 4.16 | 0.434547 |
| 2 | 5.98 | not given | not given | 5.37 | 1.81 | 3.15 | 1.436091 |
| 3 | 16.1 | 2.67 | 2 | 6.84 | 0.34 | 4.19 | 0.398765 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.266 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 7.309 | 1.01 | 1.603112 / 60.7 | element 2 |
| 3 | -76.889 | 0.04 | air |  |
| 4 | 6.599 | 0.58 | 1.696797 / 55.5 | element 3 |
| 5 | 17.367 | d5 | air |  |
| 6 | 8.25 | 0.16 | 1.882997 / 40.8 | element 4 |
| 7 | 1.567 | 0.67 | air |  |
| 8 | -6.044 | 0.14 | 1.882997 / 40.8 | element 5 |
| 9 | 9.892 | 0.11 | air |  |
| 10 | 3.116 | 0.55 | 1.84666 / 23.8 | element 6 |
| 11 | -5.918 | 0.05 | air |  |
| 12 | -4.064 | 0.14 | 1.772499 / 49.6 | element 7 |
| 13 | 10.682 | d13 | air |  |
| 14 | infinity | 0.66 | air | stop |
| 15 | -3.562 | 0.18 | 1.772499 / 49.6 | element 8 |
| 16 | -16.115 | 0.32 | air |  |
| 17 | 12.11 | 0.81 | 1.603112 / 60.7 | element 9, asphere |
| 18 | -3.604 | d18 | air |  |
| 19 | 5.099 | 0.66 | 1.583126 / 59.4 | element 10, asphere |
| 20 | -27.004 | 0.3 | air |  |
| 21 | 12.568 | 0.18 | 1.84666 / 23.8 | element 11 |
| 22 | 4.078 | 0.78 | 1.48749 / 70.2 | element 12 |
| 23 | -5.659 | 0.35 | air |  |
| 24 | infinity | 0.35 | 1.51633 / 64.2 |  |
| 25 | infinity | 0.71 | air |  |
| 26 | infinity | 0.24 | 1.55 / 60 |  |
| 27 | infinity | 3.54 | 1.58913 / 61.2 |  |
| 28 | infinity | 0.42 | 1.52 / 64 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 25.6943 | -6.08402E-03 | -1.11466E-04 | -2.83007E-05 |
| 19 | 0.627497 | -3.50832E-03 | 4.82436E-05 | -1.48759E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 5.98 | mm | 0.0239 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 16.1 | mm | 0.0644 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
