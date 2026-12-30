# Zoom lens of three single lenses, f = 1 to 5 mm

- lens: US5991096A/embodiment-3
- source: US5991096A
- example: Third embodiment, Table 4
- type: zoom lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 1 to 5
- wavelength_um: 0.5876
- reading: AI

## Description

A study by Kodak of how a zoom lens with the ranges 1 to 5 can move: positive, negative, positive.
Each group is one thin lens with the index 2.0, so the picture is not corrected. It shows the first
layout of a zoom lens and is a simple test for zoom positions. The patent calls this one K = 0.9:
the length at the magnification -1 of the middle lens divided by the length at the longest focal
length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | th2 | th4 | th6 |
|---|---|---|---|---|
| 1 | 5 | 0.05 | 0.05 | 5.2634 |
| 2 | 3 | 1.945 | 0.8101 | 1.732 |
| 3 | 1.7321 | 1.5325 | 1.5325 | 1.732 |
| 4 | 1 | 0.8115 | 1.9456 | 1.7327 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.571869 | 0.1 | 2.0 |  |
| 2 | infinity | th2 | air |  |
| 3 | -1.989356 | 0.1 | 2.0 |  |
| 4 | 1.989356 | th4 | air |  |
| 5 | infinity | 0.1 | 2.0 |  |
| 6 | -1.166431 | th6 | air |  |

Materials are refractive indexes. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.02 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 3 | mm | 0.012 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 1.7321 | mm | 0.00693 | printed | table of the variable distances |
| f_4 | focal length | position 4 | 1 | mm | 0.004 | printed | table of the variable distances |
| group_1 | focal length of lens 1 |  | 3.5719 | mm | 0.0143 | printed | Table 1 |
| group_2 | focal length of lens 2 |  | -0.9823 | mm | 0.00393 | printed | Table 1 |
| group_3 | focal length of lens 3 |  | 1.1664 | mm | 0.00467 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has no unit. The patent says that the lens can be scaled to other focal lengths.
- Position 2: the printed distance to the image, 1.7320, repeats the one of position 3. The trace
  gives 1.7347.
- The table was read by an AI from the text of the patent and traced before it was taken.
