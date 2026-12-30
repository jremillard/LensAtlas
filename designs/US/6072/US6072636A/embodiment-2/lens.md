# Plastic cylinder lens that squeezes the picture of a simple camera, embodiment 2

- lens: US6072636A/embodiment-2
- source: US6072636A
- example: Embodiment 2, Tables 2 and 3, in text.md
- type: anamorphic converter
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A single plastic lens by Fuji to put in front of a simple film camera. It is curved in one direction
only. It makes the picture 5 percent smaller in this direction and leaves the other one alone.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 3. No expected value depends on it.
- F-number 10 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -19.502, x: infinity | 3 | 1.49023/57.5 | attachment lens, asphere |
| 2 | toroid | y: -20.488, x: infinity | 2 | air |  |
| 3 | sphere | 4.999 | 1.4 | 1.49023/57.5 | camera lens |
| 4 | sphere | 7.414 | 23.869 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.572265E-06 | -2.060683E-08 | -7.56014E-11 | -1.470483E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_y | focal length in the curved direction (y) |  | 25 | mm | 0.15 | printed | Table 2, in text.md |
| f_x | focal length in the other direction (x) |  | 26.3 | mm | 0.1 | printed | Table 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of the camera lens is not printed. 1.4 mm gives the printed focal lengths in both
  directions and for both embodiments, so it is used here.
- Focal lengths in the trace: 25.02 mm in y and 26.29 mm in x.
- The last thickness is the focus in x. The focus in y lies a little beside it, because the
  attachment works like a weak telescope.
- In the patent this lens is curved in the direction X. Here that direction is y.
- The conic constant is the printed K = 1.0 minus 1, by the formula of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
