# Projection lens, 8 elements, 100 mm, f/1.1

- lens: US4976525A/embodiment-2
- source: US4976525A
- example: Embodiment 2 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.1
- magnification: -0.04425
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

- Object at a distance of 2384.47 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image
  of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 213.21 | 6.43 | 1.49953 / 56.1 | element 1, asphere |
| 2 | 892.86 | 31.93 | air |  |
| 3 | -96.444 | 5.71 | 1.49953 / 56.1 | element 2, asphere |
| 4 | -99.207 | 14.3 | air |  |
| 5 | 394.3 | 22.64 | 1.59143 / 61.2 | element 3 |
| 6 | -72.15 | 2.5 | 1.72311 / 29.5 | element 4 |
| 7 | -642.64 | 1.5 | air |  |
| 8 | 69.686 | 20.29 | 1.59143 / 61.2 | element 5 |
| 9 | -751.857 | 24.04 | air |  |
| 10 | 636.07 | 5 | 1.49953 / 56.1 | element 6 |
| 11 | -587.77 | 31.97 | air | asphere |
| 12 | -39.576 | 3 | 1.49217 / 57.2 | element 7, asphere |
| 13 | infinity | 3.79 | air |  |
| 14 | infinity | 12.19 | 1.54 | element 8 |
| 15 | infinity | 0.5344374 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.221333 | -3.84252E-07 | -2.09954E-11 | -9.24327E-15 | -9.51486E-19 |
| 3 | -0.0147879 | 4.54389E-07 | -9.43218E-11 | 4.75584E-14 | -6.68362E-18 |
| 11 | -0.0135108 | 8.36081E-07 | -9.6864E-11 | 3.42831E-13 | -2.38327E-16 |
| 12 | 0.00419686 | 7.9969E-07 | -5.70252E-10 | 1.03149E-12 | -3.95263E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |
| f1 | focal length of the first lens | surfaces 1 to 2 | 558.7 | mm | 2.2 | printed | f/f1 = 0.179 of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification 22.6, from the tube to the screen, and no object distance. The
  table starts at the screen, so the magnification here is -1/22.6. The object distance and the last
  thickness are calculated from it.
- Surfaces 13 to 15 are the space SP behind the last lens and the faceplate FP of the picture tube.
- The stop is not printed. Real rays are sharp up to a half field of about 28 degrees when it lies
  near surfaces 6 and 7.
- The heading of the asphere table says "Surface 1, Surface 2", but the asterisks stand at surfaces
  1 and 3. The terms belong to surface 3: only there they give an image. The patent prints a2 =
  9.43218e-11 for it. The sign is lost: the other three embodiments print about -9e-11 at the same
  place, and with the minus sign the blur over the field falls from 1.07 to 0.14.
- The table was read by an AI from the text of the patent and traced before it was taken.
