# Projection lens, 8 elements, 141.1 mm, f/1.1

- lens: US5212597A/embodiment-5
- source: US5212597A
- example: Embodiment 5, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 141.1
- f_number: 1.1
- half_field_deg: not given
- magnification: -0.0444247001332741
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Projection lens system for
projectors". It has 8 elements and 8 aspheric surfaces. The focal length is 141.1 mm at f/1.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3347.4 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 233.78 | 12 | 1.49217 / 57.2 | element 1, asphere |
| 2 | infinity | 33.49 | air | asphere |
| 3 | -112.78 | 10 | 1.49217 / 57.2 | element 2, asphere |
| 4 | -105.35 | 17.15 | air | asphere |
| 5 | -147.65 | 4.5 | 1.59155 / 36.8 | element 3 |
| 6 | 139.78 | 1.36 | air |  |
| 7 | 138.64 | 26.95 | 1.7389 / 54.2 | element 4 |
| 8 | -295.78 | 6.66 | air |  |
| 9 | 102.65 | 38.8 | 1.60586 / 63 | element 5 |
| 10 | -162.52 | 4.75 | 1.8516 / 30.2 | element 6 |
| 11 | -405.54 | 32.51 | air |  |
| 12 | -403.43 | 9 | 1.49217 / 57.2 | element 7, asphere |
| 13 | -282.91 | 37.24 | air | asphere |
| 14 | -60.3 | 4.9 | 1.49217 / 57.2 | element 8, asphere |
| 15 | -1941.46 | 5.4 | air | asphere |
| 16 | infinity | 6.5 | 1.54212 |  |
| 17 | infinity | 4.81 | 1.43 |  |
| 18 | infinity | 5.75 | 1.57125 |  |
| 19 | infinity | 0.322603 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.315002E-07 | -8.3303212E-12 | -6.2695348E-16 | -1.7725284E-19 |
| 2 | 0 | 2.1684066E-08 | 4.0831475E-12 | -7.1172807E-16 | -1.0935648E-19 |
| 3 | 0 | 6.3715896E-07 | -7.7727237E-11 | 6.3176244E-15 | -1.9108412E-19 |
| 4 | 0 | 4.6533706E-07 | -7.5139162E-11 | 6.7069834E-15 | -2.425135E-19 |
| 12 | 0 | -7.8200334E-07 | 3.1862923E-11 | -8.6099283E-16 | -1.1342997E-21 |
| 13 | 0 | -4.3268398E-07 | -1.2927298E-11 | 3.5458889E-14 | -1.1489533E-17 |
| 14 | 0 | 1.901696E-07 | -1.6952749E-10 | 9.3618812E-14 | -1.9716303E-17 |
| 15 | 0 | -1.2723903E-07 | -3.7573942E-11 | 4.6667094E-15 | 3.8043569E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 141.1 | mm | 0.564 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints a projection magnification of 22.51; the light runs here from the screen to the
  picture tube, so it is, -0.0444247001332741, and no object distance. The object distance was
  calculated from it.
