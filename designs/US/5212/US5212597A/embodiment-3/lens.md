# Projection lens, 8 elements, 140.5 mm, f/1.1

- lens: US5212597A/embodiment-3
- source: US5212597A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 140.5
- f_number: 1.1
- half_field_deg: not given
- magnification: -0.04424778761061947
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Projection lens system for
projectors". It has 8 elements and 8 aspheric surfaces. The focal length is 140.5 mm at f/1.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3351.15 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 226.97 | 9 | 1.49217 / 57.2 | element 1, asphere |
| 2 | 834 | 27.67 | air | asphere |
| 3 | -98.553 | 8 | 1.49217 / 57.2 | element 2, asphere |
| 4 | -123.93 | 17.68 | air | asphere |
| 5 | 395.14 | 30 | 1.61089 / 62.7 | element 3 |
| 6 | -161.07 | 0.98 | air |  |
| 7 | -211.84 | 4.5 | 1.72692 / 28.9 | element 4 |
| 8 | 923.43 | 15.17 | air |  |
| 9 | 100.21 | 42 | 1.61934 / 61.6 | element 5 |
| 10 | -154.42 | 4.75 | 1.65552 / 32.4 | element 6 |
| 11 | -438.6 | 24.67 | air |  |
| 12 | -398.6 | 7 | 1.49217 / 57.2 | element 7, asphere |
| 13 | -425.48 | 41.88 | air | asphere |
| 14 | -59.39 | 4.9 | 1.49217 / 57.2 | element 8, asphere |
| 15 | -1730.4 | 5.4 | air | asphere |
| 16 | infinity | 6.5 | 1.54212 |  |
| 17 | infinity | 4.81 | 1.43 |  |
| 18 | infinity | 5.75 | 1.57125 |  |
| 19 | infinity | 0.225212 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.3340655E-07 | -2.9119908E-12 | -5.5114775E-16 | -2.1577888E-19 |
| 2 | 0 | 6.4596038E-09 | 7.1057074E-12 | -2.7987945E-16 | -8.9482018E-20 |
| 3 | 0 | 6.3927556E-07 | -7.3880579E-11 | 6.8221852E-15 | -1.8996932E-19 |
| 4 | 0 | 4.807935E-07 | -7.2752777E-11 | 6.3614033E-15 | -2.7790814E-19 |
| 12 | 0 | -6.762637E-07 | 3.808941E-11 | -9.4123237E-16 | -3.4484476E-20 |
| 13 | 0 | -4.068044E-07 | -1.287031E-11 | 3.5311983E-14 | -1.1520449E-17 |
| 14 | 0 | 1.2343037E-07 | -1.7756649E-10 | 9.3258252E-14 | -1.9751972E-17 |
| 15 | 0 | -3.0583151E-08 | -2.6169089E-11 | 4.5657601E-15 | 3.2707911E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 140.5 | mm | 0.562 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints a projection magnification of 22.6; the light runs here from the screen to the
  picture tube, so it is, -0.04424778761061947, and no object distance. The object distance was
  calculated from it.
