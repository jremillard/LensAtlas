# Small lens for an image sensor, 2 elements, 6.01 mm, f/2

- lens: US5251069A/example-1
- source: US5251069A
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.01
- f_number: 2.0
- magnification: -0.02
- wavelength_um: 0.5461
- reading: AI

## Description

A small, fast lens by Asahi Kogaku (Pentax) for an image sensor in a door phone or a similar small
camera: a thick front lens and a weak correcting lens near the image, with the cover glass of the
sensor behind it. 2 elements, 4 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 308.386 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.042 | 5.74 | 1.49399 / 57.4 | element 1, asphere |
| 2 | 12.99 | 0.5 | air | asphere |
| 3 | 3 | 1 | 1.49399 / 57.4 | element 2, asphere |
| 4 | 2.66 | 0.5 | air | asphere |
| 5 | infinity | 0.7 | 1.51825 / 64.1 | cover glass |
| 6 | infinity | 0.1791 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.94624 | 7.13727E-03 | 7.7811E-06 | 0 | 0 |
| 2 | -1.3005 | -1.35549E-02 | 2.97119E-03 | 0 | 0 |
| 3 | -0.978653 | -4.28196E-02 | 7.59195E-03 | -6.37356E-04 | -3.19293E-06 |
| 4 | -7.89604 | 2.27504E-03 | -4.38489E-03 | 1.02247E-03 | -7.49587E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.01 | mm | 0.024 | printed | Table 1 in text.md |
| magnification | magnification |  | -0.02 | 1 | 0.0002 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated from the printed magnification, -0.02. The last thickness is the
  paraxial image of the object.
- The patent names 546 nm as the main wavelength and prints the index at 588 nm and at the e line.
  The index at the e line stands here: only with it the printed focal length follows.
- A6 of surface 4 is printed as "-0.438489 .times.`10-2". It is read as -0.438489E-2.
- The table was read by an AI from the text of the patent and traced before it was taken.
