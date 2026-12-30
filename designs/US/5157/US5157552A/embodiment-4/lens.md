# Reproduction lens, 10 elements, 22.493 to 25.6 mm, f/7

- lens: US5157552A/embodiment-4
- source: US5157552A
- example: Table 4, Embodiment 4 in text.md
- type: reproduction lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 22.493 to 25.6
- f_number: 7
- magnification: -1.25 to -0.6
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system for a limited
conjugate distance". It has 10 elements and 1 aspheric surface. The focal length is 22.493 to 25.6
mm at f/7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d6 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 25.6 | 5.4371 | 7 | 9.4 | 35 | 30.94941 |
| 2 | 24.802 | 12.1688 | 7 | 6.693 | 30.975 | 30.94936 |
| 3 | 22.493 | 34.6135 | 7 | 2.361 | 12.867 | 30.94941 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.996 | 1.421 | 1.717 / 47.86 | element 1 |
| 2 | 11.336 | 2.5 | air |  |
| 3 | 91.467 | 1.184 | 1.717 / 47.86 | element 2 |
| 4 | 13.911 | 2.5 | air |  |
| 5 | 13.605 | 2.132 | 1.65446 / 33.86 | element 3 |
| 6 | 23.405 | d6 | air |  |
| 7 | 11.398 | 2.882 | 1.4931 / 83.58 | element 4 |
| 8 | -31.388 | 1.769 | air |  |
| 9 | 44.532 | 2.5 | 1.584 / 31 | element 5 |
| 10 | 91.14 | 2 | air | asphere |
| 11 | -33.272 | 1.863 | 1.834 / 37.05 | element 6 |
| 12 | 30.531 | 0.553 | air |  |
| 13 | -177.983 | 2.527 | 1.51742 / 52.41 | element 7 |
| 14 | -15.058 | d14 | air |  |
| 15 | 81.786 | 3 | 1.5168 / 64.2 | element 8 |
| 16 | -39.39 | 0.12 | air |  |
| 17 | 46.028 | 3.2 | 1.5168 / 64.2 | element 9 |
| 18 | -23.423 | 1 | air |  |
| 19 | -24 | 1 | 1.84666 / 23.82 | element 10 |
| 20 | -93.001 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | 2.0919E-04 | 2.08E-06 | 2E-08 | -5.73E-10 | 6.2801E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.6 | mm | 0.102 | printed | Table 4, Embodiment 4 in text.md |
| magnification_1 | magnification | position 1 | -1.25 |  | 0.006 | printed | Table 4 in text.md |
| magnification_2 | magnification | position 2 | -1 |  | 0.006 | printed | Table 4 in text.md |
| magnification_3 | magnification | position 3 | -0.6 |  | 0.006 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the object stands in the front focus of the two front lens units together; the
  object distances here are calculated from that. The printed magnifications then come out.
- The aperture number is printed as F_NO = -7.0; it is that of the image side, as entered here it
  only sets the size of the bundle.
- d of surface 18 is printed as "d_16".
- No conic constant is printed for the aspheric surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
