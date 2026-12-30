# Camera lens, 4 elements, 100 mm, f/4

- lens: US4767201A/embodiment-21
- source: US4767201A
- example: Embodiment 21 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 4
elements and 3 aspheric surfaces. The focal length is 100 mm at f/4, with a half field of 34.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.201 | 8.34 | 1.60311 / 60.7 | element 1 |
| 2 | 52.395 | 3.4 | air |  |
| 3 | -84.495 | 2.04 | 1.84666 / 23.9 | element 2 |
| 4 | 54.121 | 3.06 | air | asphere |
| 5 | 46.243 | 7.49 | 1.63636 / 35.4 | element 3 |
| 6 | -54.233 | 27.48 | air |  |
| 7 | -17.268 | 2.72 | 1.492 / 55 | element 4, asphere |
| 8 | -18.407 | 39.77 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0.725658 | -1.83166E-03 | 1.65603E-06 | 1.26256E-07 | -1.16131E-09 | -7.85177E-11 | -1.65031E-12 | -2.58014E-14 | -3.56798E-16 |
| 7 | -0.0290324 | -8.22825E-03 | 2.11074E-06 | 1.16238E-07 | -5.37651E-09 | -1.89416E-10 | -4.04697E-12 | -7.18433E-14 | -1.15012E-15 |
| 8 | -1.31094 | 3.70784E-03 | -5.84832E-06 | -9.85714E-08 | -2.50923E-09 | -2.16196E-11 | -6.97822E-12 | 6.37312E-14 | 8.77321E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 21 in text.md |
| bf | paraxial focus from the last surface |  | 39.77 | mm | 0.6 | printed | Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The term A3 (power 5) of surface 8 is printed with the exponent D-18. D-08 is meant: with it the
  printed displacement of the surface follows exactly (0.5569 x 10^-2).
- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
