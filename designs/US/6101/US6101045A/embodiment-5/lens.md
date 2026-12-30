# Zoom lens, 5 elements, 36 to 68.6 mm, f/3.57 to 6.81

- lens: US6101045A/embodiment-5
- source: US6101045A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68.6
- f_number: 3.57 to 6.81
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 36 to 68.6 mm at f/3.57 to 6.81. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d11 |
|---|---|---|---|---|
| 1 | 36 | 3.57 | 12.089 | 7.358341 |
| 2 | 50 | 4.96 | 7.028 | 19.98342 |
| 3 | 68.6 | 6.81 | 3.5 | 36.75436 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.117 | 2.485 | 1.84506 / 23.66 | element 1, asphere |
| 2 | 24.487 | 3.803 | air | asphere |
| 3 | -370.113 | 3.854 | 1.5168 / 64.2 | element 2 |
| 4 | -13.069 | 1.261 | air |  |
| 5 | infinity | 1.261 | air | stop |
| 6 | 32.401 | 2.028 | 1.5168 / 64.2 | element 3, asphere |
| 7 | 85 | d7 | air |  |
| 8 | -33.106 | 3.397 | 1.5251 / 56.38 | element 4, asphere |
| 9 | -22.27 | 5.042 | air |  |
| 10 | -10.324 | 1.261 | 1.713 / 53.93 | element 5 |
| 11 | -39.54 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0047 | 0 | -2.4279759E-04 | 0 | -4.2126858E-07 | 0 | 2.5437191E-09 | 0 | -2.8686297E-10 | 0 | 4.2969158E-12 | 0 |
| 2 | 0 | 0 | -2.1274712E-04 | 0 | 1.3146605E-06 | 0 | -5.6256766E-08 | 0 | 1.2424906E-09 | 0 | -8.941574E-12 | 0 |
| 6 | 0 | 0 | 0 | 0 | 6.5996618E-07 | 0 | -3.6475126E-08 | 0 | 6.887753E-10 | 0 | 0 | -1.0873675E-13 |
| 8 | 0 | 5.4419114E-05 | 4.8059016E-05 | 3.0448522E-06 | -1.9922398E-07 | -3.6342435E-08 | 2.8682819E-08 | -1.9327248E-09 | -7.7665404E-11 | -1.2610123E-12 | 1.060966E-12 | -4.2068622E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 68.6 | mm | 0.274 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two printed numbers have a slip that can be read in one way only: 0.1314660 5E-5 is taken as
  0.13146605E-5 and -0.89.415740E-11 as -0.89415740E-11.
- The table was read by an AI from the text of the patent and traced before it was taken.
