# Miniature camera lens, 4 elements, 4.655 mm, f/2.8

- lens: US7817356B2/embodiment-4
- source: US7817356B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.655
- f_number: 2.8
- half_field_deg: 32.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SEIKO Precision Inc. from the patent "Imaging lens, and imaging apparatus
and mobile terminal apparatus using the same". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.655 mm at f/2.8, with a half field of 32.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.533 | 0.942 | 1.53116 / 56 | 2 in the patent, element 1, asphere |
| 2 | -3.084 | 0.1 | air | 3 in the patent, asphere |
| 3 | -5.585 | 0.49 | 1.607 / 27 | 4 in the patent, element 2, asphere |
| 4 | 6.13 | 0.785 | air | 5 in the patent, asphere |
| 5 | -1.466 | 0.641 | 1.53116 / 56 | 6 in the patent, element 3, asphere |
| 6 | -1.079 | 0.1 | air | 7 in the patent, asphere |
| 7 | 6.4 | 1.116 | 1.53116 / 56 | 8 in the patent, element 4, asphere |
| 8 | 1.655 | 0.65 | air | 9 in the patent, asphere |
| 9 | infinity | 0.35 | 1.5168 / 64 | 10 in the patent |
| 10 | infinity | 0.725 | air | 11 in the patent |
| 11 | infinity | 0.001349 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.726475731 | -3.349243E-03 | -6.65169E-03 | -4.9408627E-02 | 4.3440464E-02 | -3.699486E-02 |
| 2 | 4.117573695 | -6.5460835E-02 | -2.162258E-02 | 2.9907053E-02 | -1.2697532E-02 | -2.04508E-03 |
| 3 | 0 | -6.5199919E-02 | -2.8933083E-02 | 4.5144977E-02 | -2.09306E-04 | -1.82799E-03 |
| 4 | 3.513597764 | 9.316601E-03 | -2.0723048E-02 | 1.5178551E-02 | -4.300016E-03 | 2.410221E-03 |
| 5 | 0 | 7.5413187E-02 | -1.1847085E-02 | 3.2458265E-02 | -1.581561E-02 | 6.365875E-03 |
| 6 | -0.5838724 | 9.4444192E-02 | -1.81416E-03 | 3.914018E-03 | 6.437728E-03 | -8.06788E-04 |
| 7 | -139.2542174 | -1.9783073E-02 | -8.799896E-03 | 6.925534E-03 | -2.187875E-03 | 2.4261E-04 |
| 8 | -8.268858148 | -3.4381048E-02 | 6.58013E-03 | -1.130437E-03 | 8.85848E-05 | -3.25194E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.655 | mm | 0.0186 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
