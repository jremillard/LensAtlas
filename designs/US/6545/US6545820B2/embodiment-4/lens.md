# Zoom lens, 7 elements, 29.74 to 120 mm, f/3.9 to 15.8

- lens: US6545820B2/embodiment-4
- source: US6545820B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.74 to 120
- f_number: 3.9 to 15.8
- half_field_deg: 36 to 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 7 elements and 4
aspheric surfaces. The focal length is 29.74 to 120 mm at f/3.9 to 15.8, with a half field of 36 to
10.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 29.74 | 3.9 | 36 | 9.87 | 9.900144 |
| 2 | 69 | 9.1 | 17.5 | 3.78 | 46.174791 |
| 3 | 120 | 15.8 | 10.2 | 1.81 | 93.678182 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.311 | 1.25 | 1.83481 / 42.7 | element 1, asphere |
| 2 | 12.286 | 4.01 | 1.66446 / 35.8 | element 2 |
| 3 | -37.835 | 0.12 | air |  |
| 4 | 15.811 | 4.86 | 1.48749 / 70.2 | element 3 |
| 5 | -11.02 | 1.13 | 1.80518 / 25.4 | element 4 |
| 6 | -41.27 | 0.13 | air |  |
| 7 | 50.708 | 3.01 | 1.7185 / 33.5 | element 5 |
| 8 | -16.073 | d8 | air | asphere |
| 9 | -80.297 | 3.13 | 1.6668 / 33 | element 6, asphere |
| 10 | -34.442 | 4.9 | air | asphere |
| 11 | -9.279 | 1.76 | 1.72916 / 54.7 | element 7 |
| 12 | -129.476 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.209E-05 | 2.09E-07 | 0 |
| 8 | 0 | 8.49E-05 | 1.831E-08 | 0 |
| 9 | 0 | 5.765E-05 | 9.375E-07 | 1.138E-08 |
| 10 | 0 | -3.126E-05 | 1.3E-06 | 1.879E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.74 | mm | 0.119 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 69 | mm | 0.276 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 120 | mm | 0.48 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 120.548). The
  patent means something else, or the number was misread.
- Misprints corrected: the radius of surface 1 is printed as 15.311 and taken as -15.311 and the
  radius of surface 3 is printed as 37.835 and taken as -37.835. As printed, the focal length does
  not follow from the table. A program tried every single wrong digit, lost sign and shifted decimal
  point and pairs of them. This is the change that gives the printed focal length at every position
  and the sharpest picture.
