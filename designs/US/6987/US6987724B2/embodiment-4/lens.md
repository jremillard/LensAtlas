# Blue laser disc lens with a chromatic corrector, 3 elements, 1.7824 mm

- lens: US6987724B2/embodiment-4
- source: US6987724B2
- example: Embodiment 4 in text.md
- type: objective lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.7805
- f_number: 0.588
- wavelength_um: 0.405
- reading: AI

## Description

An objective lens by Samsung Electronics Co., Ltd. from the patent "Optical pickup device having
chromatic aberration correction lens". It has 3 elements and 2 aspheric surfaces. The focal length
is 1.7805 mm at f/0.588.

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
| 1 | -1114.8292 | 1 | 1.741876 / 30.1 | element 1 |
| 2 | 2.57236 | 3 | 1.742841 / 48 | element 2 |
| 3 | -2735.69376 | 10 | air |  |
| 4 | 1.41052 | 2.75 | 1.715566 / 53.2 | element 3, asphere |
| 5 | -2.48758 | 0.271251 | air | disc, asphere |
| 6 | infinity | 0.1 | 1.621462 / 31 | disc |
| 7 | infinity | 9.24131e-05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.697423 | 1.21877E-02 | 1.86663E-03 | 4.11872E-04 | -1.45635E-04 | 6.58968E-05 | 2.2426E-05 | 5.60839E-06 | 3.078E-06 | -2.33787E-06 |
| 5 | -27.25819 | 3.59235E-01 | 7.84442E-02 | -1.72135E+00 | 1.96996E+00 | -1.11915E-10 | -9.13659E-12 | -7.35287E-13 | -1.75404E-14 | 6.3683E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of surfaces 4 and 5 (the objective lens) alone |  | 1.7824 | mm | 0.002 | printed | text.md |
| first_lens | focal length of the first lens, surfaces 1 and 2 |  | -3.45806 | mm | 0.01 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The corrector (surfaces 1 to 3) has almost no power. The patent prints its focal length as -53.80
  m; the table gives -54.3 m, because the numbers are rounded.
- Table 8 prints H of the first asphere as -0.3078E-05. Used here: +0.3078E-05. Then the light is
  sharp to less than 0.0001 mm over the whole beam, as in the other embodiments; with the minus sign
  the edge of the beam misses by 0.09 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
