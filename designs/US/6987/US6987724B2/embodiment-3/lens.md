# Blue laser disc lens with a chromatic corrector, 4 elements, 3 mm

- lens: US6987724B2/embodiment-3
- source: US6987724B2
- example: Embodiment 3 in text.md
- type: objective lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8667
- f_number: 0.773
- wavelength_um: 0.405
- reading: AI

## Description

An objective lens by Samsung Electronics Co., Ltd. from the patent "Optical pickup device having
chromatic aberration correction lens". It has 4 elements and 2 aspheric surfaces. The focal length
is 3.8667 mm at f/0.773.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The refractive index is at 405 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the back of the disc, where the data layer lies. The last thickness is the paraxial
  focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.56452 | 1 | 1.806295 / 27.5 | element 1 |
| 2 | 5.252096 | 3 | 1.605256 / 61.3 | element 2 |
| 3 | -11.863307 | 1 | 1.775916 / 28.3 | element 3 |
| 4 | 10.217745 | 10 | air |  |
| 5 | 2.0123 | 1.7 | 1.623855 / 57.8 | element 4, asphere |
| 6 | -18.075156 | 1.656 | air | disc, asphere |
| 7 | infinity | 0.6 | 1.621462 / 31 | disc |
| 8 | infinity | 0.0001892964 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -0.928355 | 7.37867E-03 | 5.15008E-04 | 1.0907E-04 | -9.6147E-05 | 7.55098E-05 | -3.42032E-05 | 9.21692E-06 | -1.37595E-06 | 8.43459E-08 |
| 6 | -135.791497 | 8.64934E-03 | -2.03022E-03 | 3.75653E-04 | -4.31759E-05 | -3.37619E-06 | -1.23502E-07 | 1.42911E-07 | 4.33818E-08 | -4.10333E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of surfaces 5 and 6 (the objective lens) alone |  | 3 | mm | 0.002 | printed | text.md |
| first_lens | focal length of the first lens, surfaces 1 and 2 |  | 26.40572 | mm | 0.01 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The corrector (surfaces 1 to 4) has almost no power. The patent prints its focal length as 116.04
  m; the table gives 117.0 m, because the numbers are rounded.
- The table was read by an AI from the text of the patent and traced before it was taken.
