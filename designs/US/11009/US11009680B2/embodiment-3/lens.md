# Miniature camera lens, 2 elements, 4.3 mm

- lens: US11009680B2/embodiment-3
- source: US11009680B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Iris lens assembly". It
has 2 elements and 4 aspheric surfaces. The focal length is 4.3 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 260 from surface 1.
- Stop: 0.3527 behind surface 3, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 1.425.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.21 | 1.516 / 58.57 |  |
| 2 | infinity | 0.05 | air |  |
| 3 | 1.3286 | 0.7905 | 1.537 / 56.11 | element 1, asphere |
| 4 | 3.6753 | 1.6364 | air | asphere |
| 5 | -4.7299 | 0.4781 | 1.622 / 23.53 | element 2, asphere |
| 6 | 11.2549 | 1.1212 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.5907 | -2.6866E-02 | -1.006E-01 | 3.3323E-01 | -7.5091E-01 | 7.7292E-01 | -3.353E-01 | 0 |
| 4 | -93.9573 | 2.5929E-01 | -5.4325E-01 | 1.2616E+00 | -1.7981E+00 | 1.4529E+00 | -4.3921E-01 | 0 |
| 5 | 1 | -3.2181E-01 | -2.0391E-01 | 6.4304E-02 | 6.9143E-01 | -3.6078E+00 | 4.9395E+00 | -2.9799E+00 |
| 6 | -99 | -2.0839E-01 | -5.3285E-02 | 2.0902E-01 | -3.5146E-01 | 2.936E-01 | -1.3678E-01 | 2.7386E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
