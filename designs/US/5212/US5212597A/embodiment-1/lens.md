# Projection lens for a television tube, 139.1 mm, F/1.1

- lens: US5212597A/embodiment-1
- source: US5212597A
- example: embodiment 1, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 139.1
- f_number: 1.1
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a video projector with cathode ray tubes, by Fuji. It throws the picture of a bright
one-color tube on a large screen, more than 22 times larger. Four aspheric plastic lenses do the
correcting, glass lenses with a cemented pair do the work. Two plates with cooling liquid between
them stand in front of the tube. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3354.2 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 255.51 | 9 | 1.49217 / 57.2 | asphere |
| 2 | -10000 | 33.49 | air | asphere |
| 3 | -108.45 | 8 | 1.49217 / 57.2 | asphere |
| 4 | -107.35 | 17.15 | air | asphere |
| 5 | -263.04 | 4.5 | 1.60647 / 34.8 |  |
| 6 | 158.17 | 1.36 | air |  |
| 7 | 142.76 | 26.95 | 1.62549 / 60.3 |  |
| 8 | -354.38 | 6.66 | air |  |
| 9 | 102.79 | 38.8 | 1.61758 / 61.9 |  |
| 10 | -165.82 | 4.75 | 1.77901 / 31.2 |  |
| 11 | -510.42 | 32.51 | air |  |
| 12 | -424.15 | 7 | 1.49217 / 57.2 | asphere |
| 13 | -255.18 | 37.24 | air | asphere |
| 14 | -60.054 | 4.9 | 1.49217 / 57.2 | asphere |
| 15 | -5112.37 | 5.4 | air | asphere |
| 16 | infinity | 6.5 | 1.54212 | glass plate |
| 17 | infinity | 4.81 | 1.43000 | cooling liquid |
| 18 | infinity | 5.75 | 1.57125 | front plate of the tube |
| 19 | infinity | 0 | air |  |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.606242E-07 | -7.806872E-12 | -9.3519385E-16 | -1.9190193E-19 |
| 2 | 0 | 1.213403E-08 | 3.194484E-12 | -5.5065225E-16 | -1.1060835E-19 |
| 3 | 0 | 5.9017775E-07 | -7.8752571E-11 | 6.8398328E-15 | -1.6511343E-19 |
| 4 | 0 | 4.2028291E-07 | -7.3297978E-11 | 6.3950345E-15 | -2.4603407E-19 |
| 12 | 0 | -7.6099417E-07 | 3.1140158E-11 | -7.5808536E-16 | 3.217374E-21 |
| 13 | 0 | -4.3355388E-07 | -1.2283814E-11 | 3.5347121E-14 | -1.149448E-17 |
| 14 | 0 | 1.3433345E-07 | -1.7046733E-10 | 9.3630054E-14 | -1.9715514E-17 |
| 15 | 0 | 8.1380438E-09 | -3.4878685E-11 | 4.6155057E-15 | 3.7494914E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 139.1 | mm | 0.83 | printed | embodiment 1 |
| magnification | magnification, image on the tube | object at the distance above | -0.043668 |  | 0.0002 | printed | embodiment 1, printed as 22.9 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: The text says that the refractive index is at the e line.
