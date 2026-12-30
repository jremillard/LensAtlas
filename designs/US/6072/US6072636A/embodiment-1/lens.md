# Plastic cylinder lens that stretches the picture of a simple camera, embodiment 1

- lens: US6072636A/embodiment-1
- source: US6072636A
- example: Embodiment 1, Table 1, in text.md
- type: anamorphic converter
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A single plastic lens by Fuji to put in front of a simple film camera. It is curved in one direction
only. It makes the picture 6 percent larger in this direction and leaves the other one alone.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 3. No expected value depends on it.
- F-number 10 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 10.898, x: infinity | 2 | 1.49023/57.5 | attachment lens |
| 2 | toroid | y: 10.24, x: infinity | 3 | air |  |
| 3 | sphere | 4.999 | 1.4 | 1.49023/57.5 | camera lens |
| 4 | sphere | 7.414 | 23.869 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_y | focal length in the curved direction (y) |  | 28 | mm | 0.15 | printed | Table 1, in text.md |
| f_x | focal length in the other direction (x) |  | 26.3 | mm | 0.1 | printed | Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of the camera lens is not printed. 1.4 mm gives the printed focal lengths in both
  directions and for both embodiments, so it is used here.
- Focal lengths in the trace: 27.98 mm in y and 26.29 mm in x.
- The last thickness is the focus in x. The focus in y lies a little beside it, because the
  attachment works like a weak telescope.
- The table was read by an AI from the text of the patent and traced before it was taken.
