# Reproduction lens, 10 elements, 20.5 to 22.666 mm, f/7

- lens: US5157552A/embodiment-2
- source: US5157552A
- example: Table 2, Embodiment 2 in text.md
- type: reproduction lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.5 to 22.666
- f_number: 7
- magnification: -1.9 to -0.8
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system for a limited
conjugate distance". It has 10 elements and 1 aspheric surface. The focal length is 20.5 to 22.666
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
| 1 | 20.5 | 30.9025 | 7 | 10 | 2.558 | 36.84548 |
| 2 | 21.321 | 30.9025 | 7 | 22.625 | 4.295 | 22.48856 |
| 3 | 22.666 | 30.9025 | 7 | 34.91 | 9.246 | 5.256459 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.001 | 1 | 1.84666 / 23.82 | element 1 |
| 2 | 24.012 | 1 | air |  |
| 3 | 23.979 | 3.2 | 1.5168 / 64.2 | element 2 |
| 4 | -46.969 | 0.12 | air |  |
| 5 | 37.889 | 3 | 1.5168 / 64.2 | element 3 |
| 6 | -79.669 | d6 | air |  |
| 7 | 17.791 | 2.527 | 1.51742 / 52.41 | element 4 |
| 8 | 133.192 | 0.8 | air |  |
| 9 | -29.953 | 1.863 | 1.834 / 37.05 | element 5 |
| 10 | 37.762 | 2.5 | air |  |
| 11 | -99.235 | 1.342 | 1.584 / 31 | element 6, asphere |
| 12 | -43.11 | 1.769 | air |  |
| 13 | 27.858 | 2.882 | 1.4931 / 83.58 | element 7 |
| 14 | -11.446 | d14 | air |  |
| 15 | -28.599 | 2.132 | 1.65446 / 33.86 | element 8 |
| 16 | -14.07 | 2.8 | air |  |
| 17 | -14.286 | 1.184 | 1.717 / 47.86 | element 9 |
| 18 | -120.538 | 2.6 | air |  |
| 19 | -11.478 | 1.421 | 1.717 / 47.86 | element 10 |
| 20 | -39.533 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -2.0919E-04 | -2.08E-06 | -2E-08 | -5.73E-10 | -6.2801E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | Table 2, Embodiment 2 in text.md |
| magnification_1 | magnification | position 1 | -1.9 |  | 0.006 | printed | Table 2 in text.md |
| image_1 | image distance from the last surface | position 1 | 36.856 | mm | 0.05 | printed | Table 2 in text.md |
| magnification_2 | magnification | position 2 | -1.4 |  | 0.006 | printed | Table 2 in text.md |
| image_2 | image distance from the last surface | position 2 | 22.493 | mm | 0.05 | printed | Table 2 in text.md |
| magnification_3 | magnification | position 3 | -0.8 |  | 0.006 | printed | Table 2 in text.md |
| image_3 | image distance from the last surface | position 3 | 5.258 | mm | 0.05 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the object stands in the front focus of the first lens group; the object
  distances here are calculated from that. The printed magnifications then come out.
- The aperture number is printed as F_NO = -7.0; it is that of the image side, as entered here it
  only sets the size of the bundle.
- No conic constant is printed for the aspheric surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
