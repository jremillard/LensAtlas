# Projection lens, 9 elements, 100 mm, f/1.1

- lens: US4976525A/embodiment-3
- source: US4976525A
- example: Embodiment 3 in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.1
- magnification: -0.0578
- wavelength_um: 0.5461
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Projection lens system for
projectors". It has 9 elements and 6 aspheric surfaces. The focal length is 100 mm at f/1.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The text says that the index is at the e line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1838.621 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image
  of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.1 | 6.43 | 1.49217 / 57.2 | element 1, asphere |
| 2 | 365.38 | 26.85 | air | asphere |
| 3 | -143.09 | 5.71 | 1.49217 / 57.2 | element 2, asphere |
| 4 | -121.46 | 11.02 | air | asphere |
| 5 | 553.29 | 22.64 | 1.59143 / 61.2 | element 3 |
| 6 | -72.75 | 2.5 | 1.72311 / 29.5 | element 4 |
| 7 | -644.49 | 6.27 | air |  |
| 8 | 69.741 | 20.29 | 1.59143 / 61.2 | element 5 |
| 9 | -748.9 | 24.09 | air |  |
| 10 | 640.68 | 5 | 1.49217 / 57.2 | element 6 |
| 11 | -492.16 | 30.5 | air | asphere |
| 12 | -40.355 | 3 | 1.49217 / 57.2 | element 7, asphere |
| 13 | infinity | 13.51 | 1.443 | element 8 |
| 14 | infinity | 5.86 | 1.54 | element 9 |
| 15 | -1780 | 0.4519281 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.220025 | -2.81464E-07 | -3.47221E-11 | -7.12764E-15 | -4.12087E-18 |
| 2 | 0.0003099 | 1.69319E-07 | 2.53737E-11 | -3.89638E-15 | -3.39891E-19 |
| 3 | 0.004382 | 2.29074E-07 | -9.78733E-11 | 5.47736E-14 | -3.69366E-18 |
| 4 | 0.0571574 | -2.35374E-07 | -2.7592E-11 | 8.79905E-15 | 1.28649E-18 |
| 11 | -0.013476 | 7.8643E-07 | -9.78588E-11 | 3.43015E-13 | -2.38324E-16 |
| 12 | 0.0135409 | 7.19052E-07 | -5.94722E-10 | 1.02119E-12 | -4.05186E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.8 | printed | Embodiment 3 in text.md |
| f1 | focal length of the first lens | surfaces 1 to 2 | 613.5 | mm | 2.5 | printed | f/f1 = 0.163 of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification 17.3, from the tube to the screen, and no object distance. The
  table starts at the screen, so the magnification here is -1/17.3. The object distance and the last
  thickness are calculated from it.
- Surfaces 13 to 15 are the space SP behind the last lens and the faceplate FP of the picture tube.
- The stop is not printed. Real rays are sharp up to a half field of about 28 degrees when it lies
  near surfaces 6 and 7.
- The printed focal length 100 is a round number: the table gives 99.28. The ratios f/f1 and f/f2
  agree, and real rays are sharpest with the table exactly as printed.
- The space SP is filled with a liquid of index 1.443. No Abbe number is printed for it. The inner
  face of the tube is curved.
- The table was read by an AI from the text of the patent and traced before it was taken.
