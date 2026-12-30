# Small lens for an image sensor, 2 elements, 5.99 mm, f/2

- lens: US5251069A/example-2
- source: US5251069A
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.99
- f_number: 2.0
- magnification: -0.02
- wavelength_um: 0.5461
- reading: AI

## Description

A small, fast lens by Asahi Kogaku (Pentax) for an image sensor in a door phone or a similar small
camera: a thick front lens and a weak correcting lens near the image, which is also the cover of the
sensor. 2 elements, 4 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 307.332 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.124 | 6 | 1.49399 / 57.4 | element 1, asphere |
| 2 | 12.581 | 0.5 | air | asphere |
| 3 | 2.366 | 1 | 1.49399 / 57.4 | element 2, asphere |
| 4 | 2.031 | 1.0525 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.87101 | 6.25802E-03 | -3.80279E-05 | 0 | 0 |
| 2 | -1.31636 | -2.58346E-02 | 4.74393E-03 | 0 | 0 |
| 3 | -1.49829 | -5.59767E-02 | 1.06388E-02 | -1.44178E-03 | 7.92364E-05 |
| 4 | -7.37499 | 4.81425E-03 | -5.00481E-03 | 9.40866E-04 | -6.45239E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.024 | printed | Table 2 in text.md |
| magnification | magnification |  | -0.02 | 1 | 0.0002 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated from the printed magnification, -0.02. The last thickness is the
  paraxial image of the object.
- The patent names 546 nm as the main wavelength and prints the index at 588 nm and at the e line.
  The index at the e line stands here: only with it the printed focal length follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
