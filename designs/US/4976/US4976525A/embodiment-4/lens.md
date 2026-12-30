# Projection lens, 8 elements, 100 mm, f/1.1

- lens: US4976525A/embodiment-4
- source: US4976525A
- example: Embodiment 4 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.1
- magnification: -0.05291
- wavelength_um: 0.5461
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Projection lens system for
projectors". It has 8 elements and 4 aspheric surfaces. The focal length is 100 mm at f/1.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The text says that the index is at the e line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2024.887 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image
  of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14285.7 | 3.57 | 1.49217 / 57.2 | element 1, asphere |
| 2 | -571.43 | 39.32 | air |  |
| 3 | 217.59 | 7.14 | 1.49217 / 57.2 | element 2, asphere |
| 4 | 375.94 | 9.77 | air |  |
| 5 | 208.85 | 22.64 | 1.59143 / 61.2 | element 3 |
| 6 | -85.036 | 2.5 | 1.72311 / 29.5 | element 4 |
| 7 | 1785.7 | 5.21 | air |  |
| 8 | 67.116 | 20.29 | 1.59143 / 61.2 | element 5 |
| 9 | -1098.9 | 17.78 | air |  |
| 10 | 240.81 | 2.64 | 1.49217 / 57.2 | element 6 |
| 11 | 502.77 | 37.7 | air | asphere |
| 12 | -36.573 | 3 | 1.49217 / 57.2 | element 7, asphere |
| 13 | infinity | 4.64 | air |  |
| 14 | infinity | 12.14 | 1.54 | element 8 |
| 15 | infinity | -0.1493833 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.221211 | -4.60253E-07 | 1.80221E-11 | -1.37957E-15 | -2.24295E-19 |
| 3 | -0.00327266 | 5.13439E-07 | -8.80387E-11 | 1.92314E-14 | -2.83344E-18 |
| 11 | -0.0126443 | 1.072E-06 | -4.88974E-11 | 3.45675E-13 | -1.90975E-16 |
| 12 | -0.039329 | 7.64942E-07 | -3.31122E-10 | 7.64502E-13 | -2.46459E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 4 in text.md |
| f1 | focal length of the first lens | surfaces 1 to 2 | 1204.8 | mm | 4.8 | printed | f/f1 = 0.083 of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification 18.9, from the tube to the screen, and no object distance. The
  table starts at the screen, so the magnification here is -1/18.9. The object distance and the last
  thickness are calculated from it.
- Surfaces 13 to 15 are the space SP behind the last lens and the faceplate FP of the picture tube.
- The stop is not printed. Real rays are sharp up to a half field of about 28 degrees when it lies
  near surfaces 6 and 7.
- The patent prints d11 = 37.07. This is a misprint for 37.7: only then the focal length is 100.0
  (100.97 as printed) and the ratio (d1 + d2 + d3 + d4)/d is 0.349 as printed (0.350 with 37.07).
- The heading of the asphere table says "Surface 1, Surface 2", but the asterisks stand at surfaces
  1 and 3. The terms belong to surface 3: only there they give an image.
- The table was read by an AI from the text of the patent and traced before it was taken.
