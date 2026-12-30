# Wide-angle lens with four plastic elements, 2.23 mm, f/1.44

- lens: US5680259A/embodiment-2
- source: US5680259A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.23
- f_number: 1.44
- half_field_deg: 59.45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle lens". It has 4 elements
and 8 aspheric surfaces. The focal length is 2.23 mm at f/1.44, with a half field of 59.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.143 | 1.6 | 1.49018 / 57.8 | element 1, asphere |
| 2 | 3.309 | 2.09 | air | asphere |
| 3 | 21.143 | 1.6 | 1.49018 / 57.8 | element 2, asphere |
| 4 | 3.309 | 3.68 | air | asphere |
| 5 | 12.285 | 2.62 | 1.49018 / 57.8 | element 3, asphere |
| 6 | -4.679 | 0.5 | air | asphere |
| 7 | 12.285 | 2.62 | 1.49018 / 57.8 | element 4, asphere |
| 8 | -4.679 | 0 | air | asphere |
| 9 | infinity | 4.53 | 1.51633 / 64.1 | cover plate |
| 10 | infinity | 2.26952 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.76136E-04 | 1.43479E-06 | -4.03001E-08 | 1.17489E-09 |
| 2 | 0 | 1.81143E-04 | -8.63009E-06 | -2.17596E-08 | -3.26368E-10 |
| 3 | 0 | -2.76136E-04 | 1.43479E-06 | -4.03001E-08 | 1.17489E-09 |
| 4 | 0 | 1.81143E-04 | -8.63009E-06 | -2.17596E-08 | -3.26368E-10 |
| 5 | 0 | -1.61728E-03 | -1.87977E-05 | -4.40311E-08 | -3.51069E-10 |
| 6 | 0 | 8.66821E-04 | 2.9337E-05 | 2.60579E-08 | -3.92899E-10 |
| 7 | 0 | -1.61728E-03 | -1.87977E-05 | -4.40311E-08 | -3.51069E-10 |
| 8 | 0 | 8.66821E-04 | 2.9337E-05 | 2.60579E-08 | -3.92899E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.23 | mm | 0.025 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length comes out 0.8 percent longer than printed, and in the same way in both
  embodiments of the patent. Radii and curvatures of the two tables agree with each other, so this
  is no misprint; the printed value may be for a shorter wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.
